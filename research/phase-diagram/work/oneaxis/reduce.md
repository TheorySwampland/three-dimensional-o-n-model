# 只给定第一层模长的原格二次读数与角增压转移

**研究推导，待复核。** [四平面定心](../centerstep/move.md)的角增压转移可只用[最优场](envelope.md)对原格同点和近邻的二次读数的估计，而且最优场只需读出**第一层**模长。这一路径取真实斜率作辅助角场的权，不需要预先控制除去模长后的预测平方。原有幂可完整保留。若最优场增压幂能严格超过 $3/2$，这一路径也就足够用于三张平面。这里仍有这个严格幂的缺口。

## 所需的估计

沿用[整枝的高斯变量](../centerstep/stream.md)和[单时刻角图](branch.md#给定记录的两层角图)。三维最近邻，$N\ge5$，零场，$m_*(\beta)=0$。$t$ 是初始偏移，$b=t^\delta$，$\delta>0$ 充分小，$s\in[b/2,b]$ 是叶的观察时刻。记每条原边 $e$ 每端 $i$ 的第一层原点、中央及叶角为 $\theta_i,\psi_e,\eta_{ei}$，第二层都加撇。只用原格上两张平面的实际复坐标 $A_i,A'_i$，取读数表
$$
               V_{ij}=A_i\overline{A'_j},\qquad
                        i=j\ \text{或}\ i\sim j .                    \tag{1}
$$
每条邻边保留两个方向。记录 $x$ 是[单时刻记录](branch.md#资料与结论)，包括两层原点、中央、叶模长以及其余坐标，**不读叶角**。记 $x_A$ 为其中第一层全部 $|A_i|,R_e,T_{ei}$。记 $Q_{n,s}(v)$ 为[最优场 (1)](envelope.md#有限图的对偶式)中的函数，用 $V$ 代替 $U$，只给定 $x_A$，体积 $n$ 仍取原格点数。该对偶式的证明只需读数有界，不要求模长为一。只给定 $x_A$ 时可再按 $x$ 积分，故 Fourier 系数仍非负。

普通律下给定 $x_A$，第一层的细分圆周图与其余 $N-2$ 维独立。后者在原格上是模长固定为 $\sqrt{1-|A_i|^2}$ 的零场球面模型，再按普通高斯通道生成第二层中央。第二层叶全部可以积分掉。这由原格点积在两组坐标上的分解与逐边高斯采样直接得到。

设 $0<\alpha<1/2$，有
$$
    \limsup_n\sup_{0<s\le1} Q_{n,s}(v)
                         \le C v^{1/(1-\alpha)}
                             \qquad (0<v\le1).                       \tag{2}
$$
上极限按[四平面定心](../centerstep/move.md)的周期顺序。则该文 (1) 的 $B_*$ 可换成 $2\alpha$。具体地，取 $m=\lfloor N/2\rfloor$，有
$$
      \frac{2g(t)}{t^2}\le C_\nu\log^{-\nu}(2/t),
                    \qquad 0<\nu<\frac{\log m}{\log(1/\alpha)}.       \tag{3}
$$
现有[支链相位预测 (1)](branch.md#资料与结论)取 $l=2$，只用 (1) 中的相位差，已经给出 (2) 中任意 $\alpha<B_*/2$。确实，两模长均由 $x$ 给定且至多一，先用条件 Jensen 删去多余记录，再按[指数传递](envelope.md#指数的双向传递)在最优律取熵密度子列，同时取趋近最坏观察时刻的序列即可。下文证从 (2) 到 (3) 的传递不要求 $2\alpha<2/3$。若能取 $\alpha>1/3$，则 $m=3$ 时也有 $\nu>1$，给出普通自由盒固定中心的结论。

## 真实斜率进入辅助场

固定转角和 $s$。重采后的真实律投到这一个时刻，记为 $\rho$，普通参考为 $\mu$。写 $L=\log(1/t)$。由[重采 (5)、(6)](../centerstep/stream.md#标记与重采)，有
$$
 D(\rho\Vert\mu)\le Cnt^2,\qquad
   R_e,R'_e\le C\sqrt L,\qquad 1/2\le T_{ei},T'_{ei}\le2.
$$
以下省略边标。第一层两条角边的强度为 $k_i=|A_i|R T_i$ 和 $c_i=T_i/s$。角增压 $a_{s,u}$ 采用放大偏移 $u=2^j t\le1/2$，斜率为
$L_i=\partial_{\log k_i} a_{s,u}$、$L'_i=\partial_{\log c_i} a_{s,u}$，后者只在本页表示第一层的强边导数。按[强边比较](../centerstep/strand.md)，$0\le L'_i\le L_i$。

先去掉 $L_i>t^{-\delta}$ 的位置。按[净流尾证明的末段](../response/passage-angle.md#熵只支付一次对数)，它们对每点转角导数的绝对贡献至多
$$
            C_\delta L^{-1/2}(g_n(2u)+t^2+e^{-c_\delta L t^{-\delta}}).
                                                                       \tag{4}
$$
这里**只用大计数**，即该文 (5)、(7) 及 $L_i\le2 E_u[H\mathbf1_{H>K}]$ 的合成，不用该文 (1) 里对小模长的粗界。转角导数的系数由该文的 $V_i L_i$ 的固定倍控制，因为 $s\sqrt L$ 有界。

对保留的边端，置 $l_i=L_i\mathbf1_{L_i\le t^{-\delta}}$。由[转角公式 (3)](../centerstep/move.md#比较两张平面)，所需角词可取
$$
 \begin{array}{c|c|c}
   w_j & r_j & d_j\\ \hline
   \theta_i-\theta'_i             & |A_i| & |A'_i|\\
   \psi-\psi'                      & R & |C'|\\
   \theta'_i-\eta_i                & 1 & |A'_i|\\
   \theta_i-\eta_i+\psi-\psi'      & 1 & |C'| .
 \end{array}                                                        \tag{5}
$$
系数绝对值至多 $C L^C l_i d_j/r_j$，均为记录可读。由[小模长概率 (4)](../response/passage-angle.md#一处四维半径的条件律)，前两行有 $\rho(r_j<y)\le C L^C y^2$，$0<y\le1$。逐层积分即得
$$
  \mathbb E_\rho[r_j^{-1}\mathbf1_{r_j<t}]\le C L^C t,\qquad
  \mathbb E_\rho[r_j^{-2}\mathbf1_{r_j\ge t}]\le C L^C.
$$
因此可逐项去掉 $r_j<t$，总的每点误差为 $C L^C t^{1-\delta}$。置
$$
       b_j=\frac{l_i d_j}{r_j}\mathbf1_{r_j\ge t},\qquad
       B=n^{-1}\mathbb E_\rho\sum_i l_i^2 .
$$
特别地 $n^{-1}\mathbb E_\rho\sum_j b_j^2\le C L^C t^{-2\delta}$。

令 $\lambda=t^{2-2\alpha}$，保留 $\rho$ 的记录边缘，把普通条件角律乘
$\exp(\lambda\sum_j b_j\cos w_j)$ 归一，得 $\sigma$。给定记录，写 $P(w)=\mathbb E_\sigma[\cos w\mid x]$。它对每个整数角词都非负。令
$$
       M=n^{-1}\mathbb E_\rho\sum_j b_j P(w_j).
$$
以带相位的余弦测真实条件预测，再按 Fourier 展开取绝对值，用无相移的辅助配分支配。该辅助对数配分增量在零与 $\lambda\sum_j b_jP(w_j)$ 之间。由[条件熵的两次使用](free.md#用辅助角图选择系数)，
$$
 \begin{aligned}
  n^{-1}\mathbb E_\rho\sum_j b_j
              |\mathbb E_\rho[e^{\mathrm i w_j}\mid x]|
          &\le Ct^2/\lambda+M,\\
  n^{-1}D(\sigma\Vert\mu)&\le Ct^2+\lambda M .
 \end{aligned}                                                       \tag{6}
$$

## 至多三次局部分部

以下将 (5) 里的每个词移到 (1)。取某些角同时等速转动的导数 $D$，令 $Dw=1$，允许反向转动。被命中的每个普通角边差 $\gamma$ 都可定向成 $D\gamma=1$，其强度记为 $J_\gamma$。在辅助角律中对 $\sin w$ 分部，得到
$$
  P(w)\le \tfrac12\sum_\gamma J_\gamma P(w-\gamma)
                      + C\lambda\sum_{j:Dw_j\ne0} b_j.             \tag{7}
$$
事实上普通边贡献为 $J_\gamma[P(w-\gamma)-P(w+\gamma)]/2$，末项由 Fourier 非负性删去。辅助项直接用绝对值，$|Dw_j|$ 一致有界。

* 对第一行只转原点 $\theta_i$，$w-\gamma$ 是邻接叶与 $\theta'_i$ 的差，每项 $J_\gamma\le C\sqrt L\, |A_i|$。对第二行同时转中央 $\psi$ 和它的两片叶，$w-\gamma$ 是相接原点与 $\psi'$ 的差，$J_\gamma\le2 R$。
* 对叶与 $\theta'_i$ 的差，转动该叶，减掉对应的 $\gamma$ 后只剩 $\theta'_i$ 与本端原点或中央的差。第三行也正是这种情形。
* 对第四行反向转动 $\eta_i$，两项分别减去 $\theta_i-\eta_i$ 与 $\psi-\eta_i$，剩下 $\psi-\psi'$ 与 $\theta_i-\psi'$。
* 凡是第一层还有中央角的情形，最后同时转这个中央及它的两片叶。上面某步若已作此转动，就不再重复。

因此至多三次使用 (7)，且只有转一片叶时需要 $c_i\le 4t^{-\delta}$。每个留下的第一层原点角 $\theta_a$ 都带有 $|A_a|$，因为它来自 $k_a$ 的一项。第一、二行还保留初次分部时出现的 $r_j$。第二层角始终不变，记作 $\xi_j$，即 $\theta'_i$ 或 $\psi'$。对每个 $j$ 有事先固定的有界大小邻近指标集 $N_j,N'_j$，反向重数也有界，使
$$
     P(w_j)\le C L^C t^{-\delta}
          \left[r_j\sum_{a\in N_j}|A_a| P(\theta_a-\xi_j)
                         +\lambda\sum_{h\in N'_j} b_h\right].         \tag{8}
$$
后续分部产生的辅助项若带 $r_j$，用 $r_j\le C\sqrt L$ 吸收。对第一项用 $b_j r_j\le l_i d_j$，记 $B'_j=d_j e^{\mathrm i\xi_j}$，即 $A'_i$ 或 $C'$。每个 $\mathbb E_\sigma[A_a\overline{B'_j}\mid x]$ 非负实，且 $l_i$ 只读 $x_A$。因此
$$
     \mathbb E_\rho[l_i d_j |A_a| P(\theta_a-\xi_j)]
         =\mathbb E_\sigma\!\left[l_i|\mathbb E_\sigma[
                                       A_a\overline{B'_j}\mid x_A]|\right].
$$
这一步在取平方**以前**删去第二层模长和其余坐标。由有界重数和 Cauchy，
$$
       M\le C L^C t^{-\delta}
                 \left[\sqrt{B A}+\lambda L^C t^{-2\delta}\right],
        \qquad
        A=n^{-1}\sum_j\sum_{a\in N_j}\mathbb E_\sigma
             |\mathbb E_\sigma[A_a\overline{B'_j}\mid x_A]|^2 .      \tag{9}
$$

若 $B'_j=C'_e$，$a$ 是 $e$ 的端点。设 $e=ih$，则普通律下
$W'_e=C'_e-\beta(A'_i+A'_h)$ 在给定全体原自旋与第一层的辅助变量后仍是各边独立的二维高斯，协方差 $\beta I$。给定这些资料，由相对于高斯乘积的熵变分，条件均值的平方和至多为条件相对熵的 $2\beta$ 倍。对 $\sigma$ 取平均，再按 $x_A$ 用条件 Jensen，利用 $|A_a|\le1$，便得
$$
        A\le C n^{-1}\big(
               \mathbb E_\sigma|\mathbb E_\sigma[V\mid x_A]|^2
                                +D(\sigma\Vert\mu)\big).
$$
这里 $B'_j=A'_i$ 时的 $a$ 只能是 $i$ 或其近邻。第二层叶角、模长均在高斯比较前积分掉。

## 回到原迭代

在 (2) 取 $v=\lambda t^{-8\delta}$。固定 $t$ 后，周期充分大时由 (6) 与[最优场对偶 (1)](envelope.md#有限图的对偶式)，
$$
       A\le C\big(v^{\alpha/(1-\alpha)}+(t^2+\lambda M)/v\big)
                    \le C(t^{2\alpha-8\delta}+t^{8\delta} M) .
$$
用到 $\alpha<1/2$。代回 (9)，将含 $\sqrt M$ 的一项吸收一半。对剩下的 $\sqrt B$ 项用 Young，不等式中其 $B$ 系数取 $t^{3\delta}$。取 $t$ 充分小，得到
$$
              M\le C_\delta t^{3\delta} B+
                          C_\delta t^{2\alpha-15\delta}.
$$
这里 $\lambda t^{-3\delta}L^C$ 已由末项控制。对 (6) 首行恢复转角导数的 $C L^C$ 因子，连同小模长误差和 (4)，再对 $s$ 在 $[b/2,b]$ 按归一化长度平均。由[叶斜率 (1)](../centerstep/drift.md#结论)，$B$ 的该平均至多为 $C t^{-\delta}[g_n(u)+t]$。最后对转角积分。任取 $E<2\alpha$，先选 $0<\delta<0.001$ 充分小，即得
$$
 \frac2{nb}\int_{b/2}^{b}
          [\nu_0 a_{s,u}-\nu_{\pi/2}a_{s,u}]\,ds
            \le\epsilon g_n(2u)+C_\epsilon t^E
$$
对任意固定 $\epsilon>0$ 成立。这正是[角增压转移 (2)](../centerstep/move.md#比较两张平面)，其后回到原记录并合成全部平面的证明不变，给 (3)。实际只在 $v=t^{2-2\alpha-8\delta}$、$b/2\le s\le b$ 用到 (2)，若右侧多一个固定对数幂，可略减 $\alpha$。
