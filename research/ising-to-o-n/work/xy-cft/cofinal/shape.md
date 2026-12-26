# 任意有限格形的面角投影和漏片强逼近

**研究推导，待复核。** 沿用[每个聚点的开盒真空循环](open.md)，无 W、U 额外条件。以下区域均在时间零整面 $\Pi$ 上。称有限格形为有限条坐标直线所划矩形中一些的并，允许读取整面、无界区域和多个孔。边界各自用同一格点约定。写 $E^\eta$ 为最大范数下的物理开增厚，$Q_E$ 为[角读数的二阶闭包](../hitting/support.md#主结论) $\mathscr D(E)$ 上的投影。

## 一条有限线网的删除

若 $Z$ 为有限格形，$\Gamma$ 为有限张有界横纵线段之并，线段同 $\partial Z$ 不共线，允许横纵线段相交。$S_w$ 为 $\Gamma$ 的宽 $w$ 邻域。对每个 $\psi\in\mathcal H$ 有
$$
                  \|(Q_{Z\cup S_w}-Q_Z)\psi\|_2\longrightarrow0 .
                                                                    \tag{1}
$$
由[稀疏孔的预测](../separated/aperture.md#整面预测)，$\psi$ 在二阶可任意准确地由离开 $\Gamma$ 某正距离 $\rho$ 的一致有界整面函数近似。再用[内部网格的删法](reset.md#除去网格)。具体地，将 $\Gamma$ 在原端点、相交点及同 $\partial Z$ 的交点分段，先合并共线重叠段。以 $\tau\ll\rho$，取掉各端点及交点周围的 $\tau$ 小方片。余下位于 $Z$ 外的线段彼此及同 $Z$、近似函数均正离，用[细管对整个外部](../action/line.md#结论)上盖联合信息，沿格距超滤后令 $w\downarrow0$，得零。端点逐个补回，用[逐聚点的远端增益 (2)](../armmotion/subsequence.md#双白环的远端增益)及差的符号，每份至多付 $C_\rho \tau^{d_--\epsilon}$ 的一阶预测差。条件记录的矩形数对 $w,\tau$ 有共同上界。最后送 $\tau$ 再送原逼近误差到零。这里只在角投影处使用 (1)，没有断言联合量子测试可直接去掉这些缝。

## 投影不增加物理支撑

对任意有限格形 $E$，
$$
       \boxed{\qquad
          P_{\rm mag}\mathscr D(E)\subset\mathscr D(E^\eta)
                                  \qquad(\eta>0).
             \qquad}                                               \tag{2}
$$
若 $E$ 有界还可将 $P_{\rm mag}$ 换成 $P_{\rm f}$。先取有界 $E$，选一张大方框 $B$ 严格含它及其 $2\eta$ 增厚。按边长小于 $\eta/20$ 的等距小格剖分 $B$，可先选网格再选 $B$。取碰到 $E$ 的各格之并 $Z_0$，另加入它们的一圈邻格。每个其余网格小方片内缩 $w$，取这些内缩片为一组正离的孔。令 $A_w$ 为 $B$ 除去这些孔后的区域，包含 $E$。对 $f\in\mathscr D(E)$，由[已有的有界框与正离孔 (1)](../hitting/support.md#主结论)有
$$
     h=P_{\rm f}f=P_{\rm mag}f\in\mathcal H\cap\mathscr D(A_w^{w/4}).
$$
这一应用对每个固定小 $w>0$ 单独作。$A_w^{w/4}$ 含在 $Z_0^{2w}$ 以及网格与大框边界的 $2w$ 邻域的并内。取固定小 $\rho>0$，使 $Z=Z_0^\rho\subset E^\eta$，同时 $\partial Z$ 不同这些线段共线，只须避开有限多个值。于是对所有充分小 $w$ 有 $Q_{Z\cup S_{2w}}h=h$。由 (1) 即得 $Q_Zh=h$。

对一般 $E$，有
$$
                Q_E\psi=\lim_{L\to\infty}
                          Q_{E\cap[-L,L]^2}\psi\quad(\psi\in\mathcal H).
                                                                    \tag{3}
$$
确实[截到大盒 (7)](../hitting/support.md#半面及其内孔)的证明只用截断后几何的长方体数统一有界及[逐聚点远端增益](../armmotion/subsequence.md#双白环的远端增益)。若 $f\in\mathscr D(E)$，在任意磁测试 $\psi$ 上用 (3)，得
$$
      P_{\rm mag} Q_{E\cap[-L,L]^2} f
                             \rightharpoonup P_{\rm mag} f.
$$
左端都在 $\mathscr D(E^\eta)$，故得 (2)，不要求整个整面角空间上 (3) 成立。

若 $E_t$ 为一参数有限格形，并满足 $s<t$ 时 $E_s$ 的某正增厚含在 $E_t$ 内，则除了可数个 $t$ 外，$Q_{E_t}$ 保持 $\mathcal H$。事实上对可分磁空间同时选取投影从两侧连续的参数。取 $\psi\in\mathcal H$，$u=Q_{E_t}\psi$。由 (2) 知 $P_{\rm mag}u\in\mathscr D(E_s)$ 对每个 $s>t$ 成立。故
$$
           \|u\|^2=\langle\psi,P_{\rm mag}u\rangle
                            =\langle Q_{E_t}\psi,P_{\rm mag}u\rangle ,
$$
第二个等号用 $s\downarrow t$，得 $u=P_{\rm mag}u$。以下称这种投影参数为正则，包含所述两侧连续性。

## 外部或有孔部分的局部磁乘子

设 $E$ 漏去一个开盒 $O$ 且有正余量，$h\in\mathscr D(E)\cap\mathcal H$ 有界。任给 $\eta,e>0$，可在固定漏去 $O'\Subset O$ 的条件下，取有限个直径小于 $e$ 的正离小坐标矩形 $B_i\Subset E^\eta$ 上磁乘子乘积的有限和，使
$$
          b(h)\ \text{在 }\mathcal K_0\text{ 上由这些和强星逼近} .   \tag{4}
$$
有限和范数可取 $\|h\|_\infty$。若指定漏片，先减小 $\eta$。具体地，按 (3) 先用大盒中 $E$ 的条件平均在二阶逼近 $h$，按上确界截断。再取其磁投影，仍保持上确界，可用有界区域上 $P_{\rm f}=P_{\rm mag}$ 及热算子收缩性。由 (2) 已在同一有界盒及 $E$ 的任意小增厚中可读。故可取有界物理支撑的磁角代表，由[任意网格的乘子分解](grid.md#结论)得小片有限和。所有截断及近似留出同一 $O'$，所以[共同漏片的强星提升 (2)、(3)](open.md#一个共同的小开盒)可以应用。

若 $E=E_1\cup E_2$，给定正宽重叠，即每个在 $E^\eta$ 内的充分小方格都含在 $E_1$ 或 $E_2$ 中，也可逐项把乘积分成两组。更常用的情形是 $E$ 本身要求严格支撑，取其正则参数，先用略小的正则区域条件平均逼近，使 (4) 中全部小片都在原 $E$ 内。此时只须 $E_1\cup E_2=E$ 且两份各自独有的部分正离。
