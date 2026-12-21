# 用一枚外层时间标记转移真实终点附近的步列事件

**研究推导，待复核。** 采用[任意弱外端的等号](../interior/equality.md)的三维临界自由 XY、W、无纯接触子列、普通上纪录及同一共同聚点。$N=R^3$，$m_R=N b_R$，$g_R$ 为全格一荷轴值，$b_R$ 为二荷轴值的平方根。$0\le J\le\beta_\chi$，在 $Q_{L_R R}$ 内全保留，$L_R\to\infty$，$w$ 在其外。写
$$
 h_R(x)=G^J_{wx}/\bar h,\qquad
 \bar h=|Q_R|^{-1}\sum_{Q_R}G^J_{wx}>0 .
$$
$h$ 是 $h_R$ 的局部弱极限。取非负非零光滑紧支终点窗 $f$，在 $\sum_b f(b/R)\mu^J_{wb}$ 上除以其总质量取概率 $\mathbb P_R$。从真实终点 $b$ 起反读步列、实际时间，记 $\tau_d$ 为反读首次离开 $b+Q_{\lfloor dR\rfloor}$ 的到达步，尚未读该步的时间。下面 $A_R$ 是在此时可判定的任一 $[0,1]$ 权。规则允许依赖已知的 $b$，当改换另一端时保持相同。

## 带一枚时间标记的比较

固定 $d>0$。设对每个 $C>\delta>4d$，从 $b$ 到 $z$ 的全格普通桥满足
$$
   \limsup_R\frac1{N^2g_R}
      \sum_{\substack{|b|,|z|\le CR\\ |z-b|\ge\delta R}}
                      \int A_R\,d\mu^{\rm full}_{bz}=0 .             \tag{1}
$$
只需要在包含终点窗的有界区对 $b$ 使用该式。全格读数可在自由盒取上极限。则对每个固定 $s>16d$，
$$
       \limsup_R \mathbb E_R[A_R Z_{s,R}]=0,\qquad
       Z_{s,R}=\frac1{\alpha I_s m_R}
                       \sum_y \phi_s((y-b)/R)T_y.                    \tag{2}
$$
这里 $\alpha,G$ 为一访公式的链系数及磁核，$\phi_s(u)=s^{-3}\phi(u/s)$，$\phi$ 是支在 $1<|u|_2<2$ 的光滑概率窗，$I_s=\int\phi_s G$。即使 $h$ 不恒定，(2) 也成立。更一般地，可将 $s$ 壳换成任何与反读盒相隔正距的固定外部紧窗，只需 (1) 在相应外窗成立。

证明中允许 $\mu^J_{bz}$ 与 $\mu^{\rm full}_{bz}$ 的互换。在固定宏观有界窗内且端距有正下界，两测度的总变差是 $o(g_R)$，一致于端点。这是[近链比较](../interior/polynomial.md#弱极限的三个系数)，也可直接在全格取一座趋大的完整内盒。留在其中的路径删掉外边权只增，流失质量至多六个反射面二点的和，而改图总质量不增。因此 (1) 对 $J$ 仍成立。

固定 $b$，反读到 $\tau_d$。记不含另一终端的前缀测度为 $\nu_b$，到达点为 $u$，剩余半径为 $p$。对当前图的 $F^p,U^p$ 按[停时换端 (2)](../clock/active.md#截止到任一前缀)把每枚外腿半径乘入。取 $y$ 在所用外壳中，令 $k$ 是在 $y+Q_{\lfloor c_s R\rfloor}$ 上的等权概率，$c_s>0$ 取到该小盒的充分大固定倍仍未动。因而 $F^p_{yk}\gtrsim_s g_R$，由[未动盒比较 (2)](../speed/arm.md#在入盒后作三角)。在**每一张**当前图上，
$$
            U^p_y(u,w) F^p_{yk}
                \le U^p_y(u,k) F^p_{yw}+F^p_{yu} U^p_y(w,k).
$$
这是[同号三角式 (3)](../../large-charge/collisionlimit.md#两条格点比较)，半径逐端相同。把含 $w$ 的两个因子各由 Ginibre 恢复到 $J$，按 $A_R\,d\nu_b$ 积分。因为 $y$ 与 $k$ 都在反读盒外，标记不可能出现在停止前，得到
$$
 \begin{aligned}
      \int A_R T_y\,d\mu^J_{wb}
        \lesssim_s \frac1{g_R}\Big[
         \bar h h_R(y)\int A_R T_y\,d\mu^J_{bk}
                  + U^J_y(w,k)\int A_R\,d\mu^J_{by}\Big] .
 \end{aligned}                                                       \tag{3}
$$
$\mu^J_{bk}$ 表示终点按 $k$ 求和。这里第一次读到的顺序为 $b$ 往外。选择 $A_R$ 不可使用另一端之后的路线。特别，(3) 没有把含前缀约束的普通桥直接放大到全格。

列出两个乘积在求和时的可积性。下文的 $k=k_y$ 随 $y$ 改变。置
$$
       P_R(y)=\frac1{N g_R b_R}
          \sum_{b:\ y\ {\rm 在相应外壳}}\int A_R T_y\,d\mu^J_{b k_y}.
$$
这里及下一式只对 $b$ 在 $\operatorname{supp} f$ 下的格点求和。$P_R(y)$ 一致有界，因为 $A_R\le1$，$T_y$ 换成三点后按 Ginibre 恢复全格，在距 $y$ 较近的腿用[近腿界](../../embedding/association/residence-power.md#结论)，其 $B$ 权求和至多 $C_s m_R$，另一腿的轴值平均至多 $C_s g_R$。同时 $N^{-1}\sum_y P_R(y)\to0$。确实将 $k_y$ 放大为 $C_s/N$ 乘一个公共大窗，仅留所需 $b,z$ 分离的约束，对时间取总和，按 (1) 及[近端时间二矩](power.md)用 Cauchy 即得。由于 $h_R$ 在有界区[一致可积](../interior/response.md#外端权的局部一致可积性)，$N^{-1}\sum_y h_R(y) P_R(y)\to0$。

另一项置
$$
       Q_R(y)=\frac1{N g_R}
          \sum_{b:\ y\ {\rm 在相应外壳}}\int A_R\,d\mu^J_{by},
       \qquad W_R(y)=\frac{U^J_y(w,k_y)}{b_R\bar h}.
$$
$Q_R$ 一致有界，计数平均趋零。$W_R$ 对于 $N^{-1}$ 计数平均一致可积。事实上在一座覆盖全部位置的固定倍格胞 $E$ 内，对任意 $B\subset E$，
$$
       \frac1N\sum_{y\in B} W_R(y)
          \lesssim_s
           \frac1{N\bar h m_R}\sum_{z\in E}
                              \int T_B\,d\mu^J_{wz}
          \lesssim_s (|B|/N)^c ,
$$
最后一步用[稀疏集时长 (1)](sparse.md)和 $\sum_{z\in E}G^J_{wz}\lesssim_E N\bar h$，$c>0$。故第二个乘积的平均也趋零。将 (3) 对 $b,y$ 求和，即得 (2)。

## 真终点的反读初段

若 $d=d_R\to0$，只要 (1) 在每对固定分离窗成立，就有
$$
                          \mathbb E_R A_R\longrightarrow0 .         \tag{4}
$$
确实对任意固定 $s>0$，(3) 的证明仍给 (2)。由[终点壳的均方平均](../interior/shell.md#一个非负的二次可积读数)及[弱端等号 (1)](../interior/equality.md)，可选趋零的 $s_j$ 使 $Z_{s_j}$ 的算术平均在 $L^2$ 收敛到一。先取有限多项，送格距到零，由 Cauchy 及 (2) 得 $\limsup_R\mathbb E_R A_R$ 至多为一减该平均的二范数。再送项数无穷，得到 (4)。

特别地，对**任意固定** $h_0>0$，有
$$
 \boxed{\qquad
     \lim_{\eta\downarrow0}\limsup_R
       \mathbb P_R\{T^{-\tau_{h_0}}\le \eta m_R\}=0 .
      \qquad}                                                       \tag{5}
$$
这里 $T^{-\tau}$ 是从真实终点开始反读到 $\tau$ 以前的总时间。证明时对任意固定 $s$ 用 $\tau_{d}$ 且 $d<\min(h_0,s/32)$，有 $T^{-\tau_d}\le T^{-\tau_{h_0}}$。故原事件乘 $Z_{s,R}$ 的积分由短前缀事件控制。[全格起点无快离 (1)](../clock/start.md#混合起点)使后者在 (1) 所需的固定分离窗中随 $\eta\downarrow0$ 趋零。先在有限多个壳中逐个这样做，随后再取壳平均，即得 (5)。这个应用不用随 $R$ 改变普通桥的出盒尺度。

## 带远壳的回返

固定 $0<c<d$。从 $b$ 起反读，在离开 $b+Q_{\lfloor cR\rfloor}$ 以后且不迟于 $\tau_d$，再到过 $b+Q_{\lfloor\epsilon R\rfloor}$，记作 $A_{c,d,\epsilon}$。由[普通桥终点的原步列迟返](../transport/variation.md#终点以未加权概率迟返)，(1) 的读数在 $\epsilon\downarrow0$ 时趋零，取测试窗覆盖分离端点即可。因此
$$
        \lim_{\epsilon\downarrow0}\limsup_R
             \mathbb E_R[\mathbf1_{A_{c,d,\epsilon}} Z_{s,R}]=0
                                      \qquad (s>16d).               \tag{6}
$$
这是对一枚更远的实际时间标记的估计，尚未去掉 $s$ 壳。下面在 $h$ 恒定时消去它。

## 内部响应恒定时可以把检验壳送到无穷

另设 $h=1$ 几乎处处，不要求 $h_R$ 逐格点收敛。则
$$
   \boxed{\qquad
         \lim_{\epsilon\downarrow0}\limsup_R
                            \mathbb P_R(A_{c,d,\epsilon})=0
                                      \qquad(0<c<d<\infty).
   \qquad}                                                         \tag{7}
$$
更一般地，对固定 $d$，凡是 (1) 成立的反读前缀事件都有 (4)。

为去掉 (2)、(6) 中的外壳，在原有共同聚点上对每个固定 $s\ge1$ 用[弱端等号](../interior/equality.md)，有 $\mathbb E Z_s=1$。再有
$$
         \sup_{s\ge1}\mathbb E Z_s^2<\infty,\qquad
         \lim_{t\to\infty}\mathbb E[Z_t Z_s]=1
                                       \quad(s\ge1\ \text{固定}).    \tag{8}
$$
先证二阶有界。只须对 $s$ 远大于终点窗的直径及离原点距离时说明。用有界个边长 $l\asymp sR$ 的格胞 $D$ 覆盖标记环带，取比例常数充分小，使 $D$ 距所有容许终点至少 $4l$。由[相对高矩 (3)](power.md)，对每个终点有
$$
         \int T_D^2\,d\mu^J_{wb}
              \lesssim \frac{g_l}{X_l}
                      \left(\bar h\sum_{z\in D}h_R(z)\right)m_l^2 .
$$
先固定 $s$ 送 $R$，括号中 $h_R$ 的平均趋一，故右侧至多 $C\bar h m_l^2$。而 $m_l/(s^3 m_R I_s)$ 的极限上界与 $s$ 无关，由 $\sqrt{K(u)}\le2\alpha G(u)$ 及[两尺度比较](../spectrum/transfer.md#普通二点与荷二的区间比较)即可。于是第一式成立。这里若只用一个包含两端及壳的整盒近端矩，会额外付终点窗以外的体积。

为证交叉矩，令 $x$ 在 $t$ 壳，$y$ 在 $s$ 壳，$b$ 是连续终点。由[对称余项 (1)](../interior/symmetric.md)及 $\lambda=\alpha$，两种时间次序之和的密度是
$$
       \alpha^2 G(x-y)\big[G(y-b)+G(x-b)\big]+E_b(x,y),
              \qquad 0\le E_b(x,y)\le K(x-y)/2.
$$
当 $t\to\infty$ 而 $s$ 固定，$G(x-y)/G(x-b)\to1$ 一致成立。事实上径向 $G$ 是 [Yukawa 混合](../passage/whole.md#径向尺度)，按固定倍率可比且 $G(u)\to0$。于是减去 $1/|u|$ 因子后的一维 Laplace 变换没有正谱隙，任意固定长度的平移比趋一。首项中带 $G(y-b)$ 的部分按两壳归一后趋于一，其余部分至多 $C G(t)/I_s$，证明 (8)。

由 (8) 可在 $16d$ 以上归纳选取趋于无穷的 $s_i$ 使任意 $j<i$ 的交叉矩距一小于 $1/i$。这些壳的算术平均在 $L^2$ 中趋一。对有限多壳先用 (6)，再按 (4) 的 Cauchy 论证即可得 (7)。

(7) 中必须先固定 $d$。反读先离开一切固定大盒，再从发散距离回到真实起点的情况仍未被 (7) 包含。取 $d\to\infty$ 的次序不能放在格距极限以前。尤其，(5) 保证靠近反读起点的第一段有时间，依然不直接保证顺读路径在首次到达终点附近以前已有时间。
