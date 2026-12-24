# 三键响应的四副本分解

取任意有限无自环铁磁 XY 图，边强 $J_e\ge0$，非负同向场可以接到共同鬼点。给整数荷 $p$ 记 $C_p=\cos(p\cdot\theta)$，$c_p=\langle C_p\rangle$。把场看作普通键时所有荷都在鬼点补到总和零。下文 $A,B,C$ 是三个这样的整数荷，允许重复。写
$$
 H_{AB}=\operatorname{Cov}(C_A,C_B),\qquad
 K_{ABC}=\langle(C_A-c_A)(C_B-c_B)(C_C-c_C)\rangle.
$$
向指数加入 $sC_C$ 时，$H_{AB}$ 对 $s$ 的零时导数就是 $K_{ABC}$。本文给出这个导数负部的一个有限图上界。三维应用仍需对负部所处的记录作估计。下文为研究推导，待复核。

## 同一个加权和

用[四副本计数 (1)](../../../ising-to-o-n/work/triality/identity.md#计数引理)的加权和 $[\cdot]$。具体地，图边的副本重数为 $m$，令 $L=\sum_e m_e$，在每条有标号副本上任选参考方向。对净出量为 $p$ 的定向按一个 Walsh 特征 $\xi$ 求和为 $v_p$，即
$$
 v_p(m,\xi)=\sum_{\epsilon\in\{\pm1\}^L\colon\ \operatorname{div}\epsilon=p}\xi(\epsilon),
 \qquad
 [F]=Z^{-4}\sum_m\left(\prod_e\frac{(J_e/2)^{m_e}}{m_e!}\right)
                  2^{-L}\sum_{\xi} F(m,\xi).
$$
这里 $Z$ 是单份积分，单点先验是 Haar 概率。四个符号和这一次取
$$
 (u,v,w,z)=(v_{A+B+C},v_{A+B-C},v_{A-B+C},v_{A-B-C}),\qquad
 \begin{pmatrix}a\\ b\\ c\\ d\end{pmatrix}
 =\frac14\begin{pmatrix}
 1&1&1&1\\
 1&1&-1&-1\\
 1&-1&1&-1\\
 1&-1&-1&1
 \end{pmatrix}\begin{pmatrix}u\\v\\w\\z\end{pmatrix}.
$$
$a,b,c,d$ 的值允许有符号。这一加权和有以下精确关系。
$$
 \boxed{\begin{aligned}
 K_{ABC}&=64[abcd],\\
 c_C H_{AB}&=[D_{AB}],&D_{AB}&=8(ab-cd)^2,\\
 c_B H_{AC}&=[D_{AC}],&D_{AC}&=8(ac-bd)^2,\\
 c_A H_{BC}&=[D_{BC}],&D_{BC}&=8(ad-bc)^2 .
 \end{aligned}}                                                     \tag{1}
$$
确实，将四个原始副本上的荷作 Hadamard 变换时，每个有方向的单色边副本对应四符号乘积为正的一列，约束逐列用 Walsh 特征平均展开即可。由此
$$
 \begin{aligned}
 \langle C_A C_B C_C\rangle
   &=\tfrac14[u^4+v^4+w^4+z^4],\\
 c_C\langle C_A C_B\rangle&=\tfrac12[u^2v^2+w^2z^2],\\
 c_B\langle C_A C_C\rangle&=\tfrac12[u^2w^2+v^2z^2],\\
 c_A\langle C_B C_C\rangle&=\tfrac12[u^2z^2+v^2w^2],\\
 c_A c_B c_C&=[uv wz].
 \end{aligned}
$$
例如 $[u^2v^2]=c_{A+B}c_C$，$[w^2z^2]=c_{A-B}c_C$。将 $\frac12(uv-wz)^2$ 写成 $8(ab-cd)^2$ 即得第一组两键式。三键式由
$$
   \sum_i u_i^4-2\sum_{i<j}u_i^2u_j^2+8uv wz
        =(u+v+w+z)(u+v-w-z)(u-v+w-z)(u-v-w+z)
$$
得到，$u_i$ 依次为 $u,v,w,z$。各四次项绝对收敛，因为 $|v_p|\le2^L$。

另记 $R=(a^2+b^2+c^2+d^2)^2$。由同一组等式有
$$
 [R]=\tfrac14\big(\langle C_A C_B C_C\rangle+
       c_A\langle C_B C_C\rangle+c_B\langle C_A C_C\rangle+c_C\langle C_A C_B\rangle\big).
                                                                    \tag{2}
$$

## 取负部的费用

在 $abcd<0$ 上取
$$
 \lambda_{AB}=\min\left\{\frac{4|ab|}{(|a|+|b|)^2},
                        \frac{4|cd|}{(|c|+|d|)^2}\right\}.
$$
其他记录取零。则 $0\le\lambda_{AB}\le1$，
$$
 \boxed{\begin{aligned}
     (-K_{ABC})_+&\le 2[\lambda_{AB}\sqrt{D_{AC}D_{BC}}],\\
     [R\lambda_{AB}^2]&\le 2c_C H_{AB}.
 \end{aligned}}                                                       \tag{3}
$$
第一式在每个负号记录上成立。写 $a',b',c',d'$ 为四个绝对值，则
$$
 \tfrac18\sqrt{D_{AC}D_{BC}}
 =(a'c'+b'd')(a'd'+b'c')
 \ge\max\{(a'+b')^2 c'd',\ (c'+d')^2 a'b'\}.
$$
第二式用 $\lambda_{AB}\sqrt R\le4(|ab|+|cd|)=4|ab-cd|$ 即得。对 $AB$ 的选择可以轮换。若只用 $\lambda\le1$，给出 $(-K_{ABC})_+\le2\sqrt{c_A c_B H_{AC}H_{BC}}$。同样 $(-K_{ABC})_+\le 2c_C H_{AB}$，后式亦可由 $Z^2H_{AB}$ 关于 $J$ 的非负展开直接得到。

因 $R$ 含 $C$ 的一条腿，可以在 $c_C>0$ 时取有限参考测度 $dP=(R/c_C)\,d[\cdot]$，记
$$
       U= c_C\frac{D_{AC}}R,\qquad V=c_C\frac{D_{BC}}R .
$$
$R=0$ 时比值置零。这些量在 **同一条记录** 上计算，$P$ 一般不是概率，$0\le U,V\le 2c_C$。于是
$$
 \int U\,dP=c_B H_{AC},\qquad \int V\,dP=c_A H_{BC},\qquad
 (-K_{ABC})_+\le 2\sqrt{2H_{AB}}\left(\int U V\,dP\right)^{1/2}.      \tag{4}
$$
更精确地可以把最后一项的积分限制在 $abcd<0$。这里已经提取一份两键协方差的平方根，待估计量是另外两种响应在同一个辅助记录上的乘积。[共同绕数反例](winding.md)说明，在任意有限图上，即便三个测量都是实际键，乘积积分也不能一致地由两个单独积分之积控制。

## 与沿闭迹的估计对接

采用[两键协方差差值](../../../ising-to-o-n/work/xy-threshold/erasure/curvature.md#足够的两点比较)中的图、插值 $s_v(t)$ 及 $h_n,\beta,b_*,d_{k_n},K(e,f)$。本节的 $K(e,f)$ 是两个端点集之间的零场二点和。取 $A=e,B=f$ 为两条普通键，$C=x-g$ 是点 $x$ 到鬼点 $g$ 的场键。各点实际场取 $u s_x(t)$，$0<u\le2h_n$。在这些参数下用上文的 $P,U,V$ 记
$$
       W_t^u(e,f;x)=\int\mathbf1_{abcd<0}\,UV\,dP.
$$
$s_x(t)=0$ 的求和项置零，其他点 $c_C>0$ 由孤点比较得到。写 $H_t^u$ 为普通键协方差。沿 $u$ 用链式法则，再对每个负导数用 (4)，得到无条件界
$$
 \boxed{\quad
 [H_t^0(e,f)-H_t^{2h_n}(e,f)]_+
 \le 2\sqrt2\int_0^{2h_n}\sqrt{H_t^u(e,f)}
             \sum_x s_x(t)\sqrt{W_t^u(e,f;x)}\,du .
 \quad}                                                             \tag{5}
$$
在积分号里用更小的上界也可以。由 $H_t^u\ge0$，先将分母正则化为 $\sqrt{H_t^u+\epsilon}$，对平方根微分并送 $\epsilon\downarrow0$，有
$$
 \big[\sqrt{H_t^0(e,f)}-\sqrt{H_t^{2h_n}(e,f)}\big]_+
 \le\sqrt2\int_0^{2h_n}\sum_x s_x(t)\sqrt{W_t^u(e,f;x)}\,du .
$$
故 (5) 中的 $\sqrt{H_t^u(e,f)}$ 也可换成 $\sqrt{H_t^0(e,f)}$，从而用 $K(e,f)$ 控制。确实零场下 $H$ 至多为两组跨键二点之积的和，见[两键比较 (1)](../../../ising-to-o-n/work/embedding/energy.md#精确比较)，增边到全格的单个二点不超过 $G_b$。

因此只须在假设温带的正测度集上，对所有充分小二进场、充分大自由盒、几乎所有闭迹和插值状态，证明
$$
       \int_0^{2h_n}\sum_x s_x(t)\sqrt{W_t^u(e,f;x)}\,du
              \le C_\beta d_{k_n}^{-2} b_*                           \tag{6}
$$
即排除温带。也可像所引两键判据一样，在根闭迹平均下只估超出 (6) 门槛的部分。**(6) 尚未证明。** 如果只知 $W$ 受两个单独响应积分的乘积控制，对 $x,u$ 再作 Cauchy 得到的仍是当前削弱图上两条普通键增场量的几何平均。还须比较当前增场量和原图，或直接对 (6) 的积分作估计。不能在这一步把 $[R\lambda^2]$ 的控制误用为在 $U\,dP$ 或 $V\,dP$ 下的同一控制。
