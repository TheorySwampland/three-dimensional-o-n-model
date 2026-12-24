# 两个实场的普通桥亲和度

**研究推导，待复核。** 有限零场铁磁单位球面图，固定整数 $N\ge2$。采用[多桥中心标记](score.md)的 $X=\sqrt2s^1$，窗 $f\ge0$，归一 $\langle X_f^2\rangle=1$，$d=1-\langle X_f^4\rangle/3$。按 $f\to f$ 普通桥的概率 $\Pi_1$ 读完，记 $q$ 为扣除全部实际时间后的剩余平方半径，$Y$ 为该图上仍用原窗的 $X_f$。置
$$
    P(t)=\langle e^{tX_f}\rangle,\quad
    M_q(t)=\langle e^{tY}\rangle_q,\quad
    m(t)=\partial_t\log P(t),\quad
    R_t=\frac{M_q(t)}{P(t)},\qquad L_t=\frac{m(t)}t .
$$
零点用 $L_0=1$。有 $\int R_t\,d\Pi_1=L_t$，因为在 $\langle X_f e^{t X_f}\rangle$ 中选出与这枚磁端接合的源腿，余下的源都在余图求和。

## 两个实场

对任意实 $a\ne b$，
$$
   \boxed{\qquad
       \int\sqrt{R_a R_b}\,d\Pi_1
             \ \ge\ \frac{m(a)-m(b)}{a-b} .
   \qquad}                                                          \tag{1}
$$
特别取 $b=0$，
$$
   \boxed{\qquad
      \int(\sqrt{R_a}-1)^2\,d\Pi_1
                       \le 1-L_a\le \tfrac12 a^2d .
   \qquad}                                                          \tag{2}
$$
末步用[实源乘积](../traceaxis/tilt.md#与普通源相同的交错)，若 $P(\sqrt{2s})=e^{c s}\prod_j(1+\lambda_j s)$，则 $c+\sum\lambda_j=1$，$\sum\lambda_j^2=d$，$1-L_a=\sum s\lambda_j^2/(1+s\lambda_j)$，$s=a^2/2$。这在 $a$ 随图增大时仍成立。对第一条桥上的任意实读数 $S$，因而
$$
 \left|\int S(R_a-1)d\Pi_1\right|^2
                  \le a^2 d\int S^2(R_a+1)d\Pi_1 .                  \tag{3}
$$

下文直接用[向量自适应 Wick 泛函](../../dimer-hit/color-wick.md)。与[相反平移](shift.md)的预先固定双线性型不同，这里让泛函和双线性型适应**所要比较的两份配分**。取等以后只需一阶微分。证明不需要新增长边。

## 两个张量同时取等

按[槽路拼接](../unmarked/extra/join.md#半径正则化和一根单色长边)的零长边情形，每点用 $n$ 个槽，以 $I$ 表全部槽，$J$ 为原耦合矩阵。取
$$
      C=(nI_{\rm site}-J/2)^{-1},\qquad
      u_i=(Cf)_i e/\sqrt2,\qquad E(t)=t^2 f^\top C f/2 ,
$$
$e$ 为第一色单位向量，矩阵、向量均按槽的位置拉回。$n$ 充分大，$C^{1/2}$ 逐项非负。对 $T\subset I$ 定义
$$
  p_T(t)=\bigotimes_{i\in T}
      \left(t u_i+2^{-1/2}\sum_\ell C^{1/2}_{i\ell}\zeta_\ell\right),
  \qquad
        H_T(t)=\mathbb E_\zeta\|\mathcal W p_T(t)\|^2 ,
$$
$\zeta_\ell$ 是各点独立的标准圆复高斯向量，$\mathcal W$ 为[高斯内积算子](../../dimer-hit/color-wick.md#有限次多项式的估计)在 $C_0=I_N$ 的取值。$H_T(t)$ 恰为均值 $t u$、协方差 $C\otimes I_N/2$ 的实高斯在剩余槽上的平方长度乘积期望。写 $H(t)=H_I(t)$。

令 $F=\mathcal W p_I(a)/\sqrt{H(a)}$，$G=\mathcal W p_I(b)/\sqrt{H(b)}$。两者在高斯内积下的范数均为一，故 $F+G$ 与 $F-G$ 的实内积为零。按[保持实内积的随机泛函 (4)](../../dimer-hit/color-wick.md#保持实内积的随机泛函)，选 $\lambda$ 保持这一对的实内积，同时对任意多项式有期望等距性。置
$$
       P_T(t)=\lambda(\mathcal W p_T(t)).
$$
按[逐槽交换型 (7)](../../dimer-hit/color-wick.md#逐槽交换不变的双线性型)对 $\lambda(F+G),\lambda(F-G)$ 选对称复双线性收缩 $B$，那么
$$
       B(\lambda(F),D)=\langle\lambda(G),D\rangle,\qquad
       B(\lambda(G),D)=\langle\lambda(F),D\rangle .
$$
只用加减两式。收缩 $B$ 逐槽交换不变，可用所引构造在各特征空间对固定坐标投影作正交化，作可测选择。撇号表示实变量微分。由等距极化，
$$
 \begin{aligned}
  &\mathbb E_\lambda\operatorname{Re}
       \{B(P_I'(a),P_I(b))-B(P_I(a),P_I'(b))\}\\
  &\qquad=\frac{\sqrt{H(a)H(b)}}2
             \left(\frac{H'(a)}{H(a)}-\frac{H'(b)}{H(b)}\right).
 \end{aligned}                                                      \tag{4}
$$
微分只落在相应的张量上。整式使用同一组 $\lambda,B$。

## 只跟踪一根带微分的交替路

固定 $\lambda,B$。在[两份张量匹配](../../dimer-hit/color-wick.md#两份张量匹配)中，$P_T(t)$ 的每个未配槽 $i$ 给 $b_i+t u_i$，其中 $b_i$ 不随 $t$ 改变。每个配对 $ij$ 给固定张量 $Q_{ij}$，其 Hilbert–Schmidt 范数至多 $C_{ij}$。导数就是选中一枚未配槽 $i$，将向量换成 $u_i$。

叠合两份匹配。从带微分的槽 $i$ 开始，先走另一份的配对边，交替前进，到另一枚未配端 $j$ 为止。若两份在 $i$ 都未配，就取单槽路且 $j=i$。给定一条有向互异槽路 $\gamma$ 及路外两份匹配，(4) 左端括号的两项各有且只有一种路内分配。把第二项在 $\gamma$ 上逐槽交换，路上边张量和 $u_i$ 与第一项完全重合，仅末端向量不同。

* 若边数为奇数，则第一项末端与起端在同一份中未配，两项作差给 $(a-b)u_j$。
* 若边数为偶数，包括单槽，第一项末端在另一份未配，作差给 $-(a-b)u_j$。

路外匹配不变，求和得到 $P_T(a),P_T(b)$，$T=I\setminus\gamma$。于是该路的贡献为
$$
      \frac{a-b}{2}\,w(\gamma)\,
           B_\gamma(P_T(a),P_T(b)),\qquad
      w(\gamma)=(Cf)_i(Cf)_j\prod_{uv\in\gamma} C_{uv} .
$$
其中 $B_\gamma$ 将两个端点 $e$、各归一张量 $Q_{uv}/C_{uv}$ 放回原来两份，并包含 $(-1)^{|\gamma|}$ 的符号，$|\gamma|$ 为槽数。零权略去。因两份内各是张量积，$B_\gamma$ 仍为收缩。没有额外的方向因子，因为起端是带微分的那一槽。将 (4) 两边同除 $(a-b)/2$，用 Cauchy 和等距性，得
$$
 \sqrt{H(a)H(b)}
       \frac{(\log H)'(a)-(\log H)'(b)}{a-b}
           \le\sum_\gamma w(\gamma)\sqrt{H_T(a)H_T(b)} .              \tag{5}
$$

## 传到实际时间

记 $c_n$ 为高斯积分的共同常数除以原图真空配分，故 $c_n e^{E(t)}H(t)\to P(t)$，一阶导数亦收敛。固定图上 $E(t),E'(t)\to0$。记 $q_i^{(n)}$ 为点 $i$ 的剩余槽数除以 $n$。对 $[0,1]^{\mathcal V}$ 上任意正连续函数 $r$，(5) 右端的平方根至多
$$
       \tfrac12\{r(q^{(n)}) H_T(a)+H_T(b)/r(q^{(n)})\}.
$$
乘以 $c_n$ 后按[槽数读出实际余量](../unmarked/extra/weak.md#槽数读出实际余量)传极限，得
$$
       \sqrt{P(a)P(b)}\frac{m(a)-m(b)}{a-b}
       \le \tfrac12\int\{r(q) M_q(a)+M_q(b)/r(q)\}\,d\Pi_1 .
$$
因在固定图上 $\sqrt{M_q(b)/M_q(a)}$ 是正连续函数，取 $r$ 为它，得到 (1)。

## 同窗方差的线性界

有绝对常数 $C$ 使
$$
       \boxed{\qquad
          \int\big(\langle Y^2\rangle_q-1\big)^2\,d\Pi_1
                                      \le C d .
       \qquad}                                                      \tag{6}
$$
这改进[相反平移 (1)](shift.md#平方差)，亦无需额外平方源。取 $s=1/16$，$u=s,2s$，写
$$
       F(u)=M_q(\sqrt{2u}),\qquad
       p(u)=u^{-1}\log F(u),\qquad V=\langle Y^2\rangle_q .
$$
因 $0\le u-\log P(\sqrt{2u})\le u^2d/2$，(2) 给
$$
               \int|\sqrt{F(u)}-e^{u/2}|^2\,d\Pi_1\le C d .
$$
只需逐图证明
$$
            (V-1)^2\le C\sum_{u=s,2s}
                             |\sqrt{F(u)}-e^{u/2}|^2 .
$$
对充分大的 $V$，以 $F(s)\ge s^2\langle Y^4\rangle_q/6\ge s^2V^2/6$ 即得。对剩余有界 $V$，由 $F\ge1$，$|p(u)-1|\lesssim|\sqrt{F(u)}-e^{u/2}|$。余图的真实半径可吸入边强及窗，故仍有 $F(u)=e^{c_q u}\prod_j(1+\mu_j u)$，$c_q+\sum_j\mu_j=V$，$\mu_j\ge0$。因此
$$
  0\le V-p(s)\le\tfrac s2\sum_j\mu_j^2,\qquad
     p(s)-p(2s)=\frac1{2s}\sum_j
          \log\left(1+\frac{s^2\mu_j^2}{1+2s\mu_j}\right)
                       \gtrsim s\sum_j\mu_j^2 .
$$
最后只用 $\mu_j\le V$ 有界。两式相加得所需的逐图比较，完成 (6)。
