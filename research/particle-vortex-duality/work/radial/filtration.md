# 首个非旋转阶只能由新增子空间读出

**研究推导，待复核。** 接[零荷与一荷](sector.md)，仍只用普通 GG 配平点。设 $d_n$ 是 $n$ 对单位荷的最高共同角频率，$d_0=0$。以下给出逐阶版本。较低阶都旋转时，下一阶只须检验一次点型在两块正交差空间之间的矩阵元。

## 交替增大的两个空间

设 $\mathcal S_j$ 是以下严格正时间向量的闭张成。共用至多 $j$ 枚正负单位点，总量子荷为 $j\bmod 2$，允许插入任意有限个互离热场与磁通分量。各枚插入可取严格分时的固定空间点。于是
$$
   \mathcal S_0=\mathcal V\subset\mathcal S_2\subset\cdots
                        \subset\mathcal H_0,\qquad
   \mathcal S_1\subset\mathcal S_3\subset\cdots\subset\mathcal H_1 .
$$
令负标号空间为零，记 $\mathcal X_j=\mathcal S_j\ominus\mathcal S_{j-2}$。两列的并各自稠密，见[端词的单位荷拆分](sector.md#从全部端词取得板的上界)。定义
$$
 M_j=\begin{cases}
        \mathcal M_1(0),& j\ \text{奇},\\
        \mathcal M_{-1}(0),& j\ \text{偶}.
      \end{cases}
$$
各空间约化平移。插入 $M_j$ 把 $\mathcal S_{j-1}$ 送至 $\mathcal S_j$，其伴随把 $\mathcal S_{j-2}$ 送至 $\mathcal S_{j-1}$，点型先取任意正时间板或在两边截到任意有限能带。这些性质从添点及再撤去板直接得到。还有
$$
       M_j:\mathcal X_{j-1}\longrightarrow
                          \mathcal X_j\oplus\mathcal X_{j-2}.       \tag{1}
$$
确实其到 $\mathcal S_{j-4}$ 的配对全为零，因伴随把后者送入 $\mathcal S_{j-3}$。这里及下文同样适用于 $K_u=H\cosh u+P_x\sinh u$ 的板及截断，理由是固定快度下可预留普通传播或截到更大的普通能带。第一次升到一荷时只有 $\mathcal X_1$。

记 $P_j$ 为到 $\mathcal X_j$ 的正交投影，$E_L(u)=\mathbf1_{K_u\le L}$，定义
$$
 \begin{aligned}
     a_{j,s}(u)&=\|P_j e^{-sK_u}M_j e^{-sK_u}P_{j-1}\|,\\
     c_{j,L}(u)&=\|P_j E_L(u) M_j E_L(u)P_{j-1}\|.
 \end{aligned}
$$

## 逐阶结论

若 $d_{j-1}=0$，则
$$
 \boxed{\quad
    \frac{d_j}{2}
       =\lim_{u\to\infty}\frac{\log^+ a_{j,s}(u)}u
       =\sup_{L<\infty}\liminf_{R\to\infty}
           \frac{\log^+\sup_{0\le u\le R} c_{j,L}(u)}{R}.
 \quad}                                                            \tag{2}
$$
取 $\log^+0=0$，板宽 $s>0$ 任意。有限 $d_j>0$ 时，$a_{j,s}(u)$ 在充分大 $u$ 上与 $e^{d_j u/2}$ 同阶，$c_{j,L}(u)$ 对充分大 $L$ 同样成立。$d_j=0$ 时两种范数分别恒定，允许为零。因而本阶旋转等价于每个正整数 $L$ 有
$$
                \liminf_{R\to\infty} e^{-4R}
                       \sup_{0\le u\le R} c_{j,L}(u)=0.            \tag{3}
$$
例如已知纯两点旋转后，四点问题中唯一须控制的部分是
$$
      \mathcal S_1
       \ \xrightarrow{\ \mathcal M_{-1}\ }\quad
                   \mathcal S_2\ominus\mathcal V ,
$$
即一枚点和任意热磁槽所生成的向量，再插入反荷后未被热磁真空读到的部分。这里只需检验这个方向，未对任意 $\mathcal H_1$ 输入要求新估计。

## 较短词的酉推进

由[角频率的单调性](degree.md#把两套点送开)，假设给 $d_i=0$ 对 $i\le j-1$ 成立。每个 $\mathcal S_i$，$0\le i\le j-1$，都有酉推进
$$
                  U_i(u):V_P(0)\longmapsto V_P(iu).
$$
这里右边按[倾斜平移](tilted.md#正半边词在纯虚角的值)拼接，若有磁通槽，分量也按复角转动。两词自配或交叉总共至多 $2i$ 枚点，故等距由[同阶热磁通协变](decoration.md#结论)给出。由小实角及沿竖条延拓得群律，如[推进构造](tilted.md#从旋转构造推进)。这些群在同奇偶的嵌套空间上相容，且各自有
$$
          H\mapsto K_u,\qquad P_x\mapsto D_u,\qquad P_y\mapsto P_y ,
                      \quad D_u=P_x\cosh u+H\sinh u .
$$
对于 $1\le i\le j-1$ 有
$$
   U_i(u)\big(e^{-sH}M_i e^{-sH}\big)\big|_{\mathcal S_{i-1}}
                 U_{i-1}(u)^*
           =\big(e^{-sK_u} M_i e^{-sK_u}\big)\big|_{\mathcal S_{i-1}} .
                                                                    \tag{4}
$$
只需在一词最前添一点后比较，余量保证全纯。有界能带版本在两边撤去传播即得。因此这些较低步的板及固定窗在快度上范数不变，投影到各自新增的空间也一样。

用 $b_{j,s},C_{j,L}$ 记 $a_{j,s},c_{j,L}$ 中将输入换成整个 $\mathcal S_{j-1}$、输出不投影的范数。由 (1) 与 (4)，有
$$
    0\le b_{j,s}(u)-a_{j,s}(u)\le C_s,\qquad
    0\le C_{j,L}(u)-c_{j,L}(u)\le C_L .                             \tag{5}
$$
事实上到 $\mathcal S_{j-2}$ 的全部输出用 (4) 中第 $j-1$ 步的伴随；到 $\mathcal X_j$ 的输出仅来自 $\mathcal X_{j-1}$。$j=1$ 时误差为零。

## 一步增长的上下界

若 $d_j<\infty$，在 $\mathcal S_{j-1}$ 上按[一对点的算子插值](sector.md#从热磁真空出发只读两点阶)作同一论证。具体令
$$
      B=e^{-sK_u} M_j e^{-sK_u},\qquad
     U=U_{j-1}(u),\qquad Q=\operatorname{proj}_{\mathcal S_{j-1}}.
$$
$U^* Q B^* B\big|_{\mathcal S_{j-1}} U$ 是 $e^u$ 的 Laurent 多项式，频率在 $[-d_j,d_j]$，因其在两端的较短词上的矩阵元至多含 $2j$ 枚单位点。故 $b_{j,s}(u)\le C_s e^{d_j u/2}$，且 $C_{j,L}(u)\le e^{2sL} b_{j,s}(u)$。若 $d_j=0$，可将 (4) 再向前一步，得新增块的两个范数也分别恒定。

反向在 $2j$ 枚点中从右往左取交替排列，靠右第一枚用 $M_1$。按[原序在全角保持的开集](sector.md#交替排列给下界)放置，任一实角先转到 $[-\pi/4,\pi/4]$，中间两枚恰为 $M_j$ 和其伴随，其余每边各 $j-1$ 枚。外向量属于 $\mathcal S_{j-1}$，复角后仍然属于该空间，范数在虚轴上不变。故对开集内每份形状
$$
                 \sup_x |f(x+iu)|\le C_{\mathbf X} b_{j,s}(u)^2 .
$$
任一出现过的负频率在此开集非零于某一点。移轮廓后得到 $\liminf_{u\to\infty} u^{-1}\log^+ b_{j,s}(u)\ge d_j/2$，有限时可取到最高频率给出带正常数的下界。结合 (5) 得 (2) 板的部分。有限 $d_j>0$ 时按[温度传播的截能](window.md#从板回到固定能带)得到 $c_{j,L}$ 的同阶结论。

最后在[总快度的有限窗公式](chain.md#固定的倾斜能量窗)中，同样取交替排列。若 $j=1$，中间只有两枚点。一般情形按该页 (2) 分解出的每一频率，最右和最左的 $j-1$ 枚点都可用 (4) 的截窗范数，间隔中的各有界谱乘子保持相应 $\mathcal S_i$。因此该页 (6) 的右边可由 $C\, C_{j,L}(u)^2$ 代替。若 (2) 右边有限为 $p_*$，据 (5) 及[固定窗恢复角系数](window.md#由固定能带恢复角系数)，本阶有 $d_j\le 2p_*$。这也处理了原来不知 $d_j$ 是否有限的情形。结合上界、(5) 以及[有限频率被八整除](degree.md#有限-fourier-支撑的向量延拓)即得 (2)–(3)。

## 若一列停止增大

若某个 $\mathcal X_j=0$，则 $\mathcal X_{j+2k}=0$ 对所有 $k\ge0$ 成立。确实任何总量子荷为 $j\bmod 2$ 的 $j+2$ 枚点词，可先在原排序上从右读 $j$ 枚形成同荷向量，再读一对反号点。前者已在 $\mathcal S_{j-2}$，故结果属于 $\mathcal S_j$。热磁槽可穿插。用[向量位置的实解析性](sector.md#一对中性点的投影条件)打开其余时间排序。更短词已在 $\mathcal S_j$，得到 $\mathcal S_{j+2}=\mathcal S_j$，重复即可。$j=1$ 时空间非零，由一枚点与其镜像的正配分即知。

若还知 $d_{j-1}=0$，则由 (2) 先得 $d_j=0$，再因每一步新块的输入或输出空间为零，归纳得全部阶旋转。$j=2$ 即前页的一对中性点条件。一般情形若全旋转失败，则在首个失败阶之前和该阶本身，两条交替的新增空间都必须逐步非零。
