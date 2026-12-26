# 标记场路以后，整行磁核与任意固定精度后验同时衰减

**研究推导，待复核。** 用[真实场路标一点](marked.md)的假设和单位。令 $x$ 为所标点，$l=1\vee|w-x|_\infty\le s/20$，$B=Q_s(x)$，$q=1-T$。用 $z_i=\sqrt{q_i}\,e^{\mathrm i\theta_i}$ 及对应的实自旋 $S_i$ 读取余图。写
$$
 \mathcal I_x(H)=\int T_x H(q)\,d\mu_{hh,h},\qquad
                 U=W^2 d_s.
$$
$\mathcal I_x(1)=2\langle z_x^2\rangle_h\le C U$，右侧一律用 $U$。给定一张余图，各次磁化和取样都在该图计算。

## 所有中间距离

对 $y\in B$，令 $k=1\vee|w-y|_\infty$。任给 $0<\alpha<D_2-2\Delta$，
$$
     \boxed{\quad
       \mathcal I_x(G^q(w,y))
           \le C U g_k\,\min\{1,(l/k)^\alpha\}.
     \quad}                                                         \tag{1}
$$
这里 $d_s$ 在所有 $k$ 上都保留。不能只把[标点公式 (1)](marked.md#三枚正腿的同号比)中的 $s$ 降到 $k$，那会把 $U$ 增大为 $W^2 d_k$。

当 $k\le100l$ 时，$G^q(w,y)\le G_\infty(w,y)+W^2\le Cg_k$，直接成立。其它情形可同样处理 $k\gtrsim s$ 时与原公式仅差固定倍数的范围。以下设 $100l<k<s/10$。用[同图切口](marked.md#保留被选格点)得到 $C_h(2x+w-y)$ 的上界任务。增边至全格，在场边的共同点 $\star$ 之外再取 $b=x+s e_1$。改用负源
$$
  Z_\omega=\frac{z_\star}W+\frac{z_b}{g_s}
                      +\frac{d_s}{d_k}\frac{z_y}{g_k}.
$$

在 $c(S)=\langle z^S \bar Z_\omega^{\,|S|}\rangle/|S|!$ 中，仍有
$$
       c(x)\gtrsim1,\qquad c(x,x)\lesssim d_s,\qquad
                  c(x,w)\lesssim d_s/d_l .
$$
前两种源位置的项正如前引证明。对含第三种位置的项，分别用下列二荷和裂腿估计，
$$
\begin{array}{ll}
  C(2x-y-\star)\lesssim W b_k,&
  C(x+w-y-\star)\lesssim W b_k/d_l,\\
  C(2x-y-b)\lesssim g_s b_k,&
  C(x+w-y-b)\lesssim g_s b_k/d_l,\\
  C(2x-2y)\lesssim b_k^2,&
  C(x+w-2y)\lesssim b_k^2/d_l .
\end{array}
$$
见[外场三点](../amplitude/external.md#当地的三点)、[留一根远腿](holder.md#保留一根外腿的裂腿界)及[增广图 (4)](ghost.md#增广图内的输入)。第三行乘源权以后只有 $d_s^2$ 或 $d_s^2/d_l$。同号稳定性给 $c(x,x,w)\lesssim d_s^2/d_l$，再只留 $2\star+y$ 得
$$
           C_h(2x+w-y)\lesssim W^2 g_k d_s d_k/d_l .
$$
故有 (1)。当 $k\asymp s$ 且 $l$ 已为 $s$ 的固定正比例时，仍可直接用总量。

由 $G^q(w,y)\le Cg_k$ 及三维严格指数 $1<2\Delta<D_2\le3/2$，有
$$
 \boxed{\quad
       \mathcal I_x\!\left[(m_w^q)^2+
         \frac1{s^3g_s}\sum_{y\in B}G^q(w,y)^2\right]
                 \le C U g_s(l/s)^\alpha.
 \quad}                                                            \tag{2}
$$
第一项用 $m_w^q\le W$ 和[标点后的磁化](marked.md)。第二项按 $k$ 分二进档，上界用 $\min(1,(l/k)^\alpha)\le(l/k)^\alpha$，再以 $g_k/g_s\lesssim (s/k)^p$ 求和，取 $p>2\Delta$ 而 $2p+\alpha<3$。因此也已包含 $w=y$ 的同点项。

## 余图的磁报告

令 $U_B^{\rm mag}=(S_i/\sqrt{s^3g_s})_{i\in B}$。在余图读
$$
              Y=L U_B^{\rm mag}+Z,\qquad
              L^{\mathsf T}L\preceq T_* I,
$$
其中 $Z$ 是独立标准高斯，记其律为 $\gamma$，$T_*<\infty$ 任意固定。报告矩阵可根据余图选择。令 $\mathcal M_w^q(Y)$ 为这张图的后验磁化向量 $\mathbb E_q[S_w\mid Y]$。允许把 $Y$ 代入实际分布 $Q_q$，只需有固定 $\delta>0,C_0<\infty$ 使
$\|dQ_q/d\gamma\|_{1+\delta}\le C_0$。例如各张图的正确报告分布自动满足，或可用未削弱原图的报告分布。则对任意 $1\le j<\infty$，
$$
  \boxed{\qquad
     \mathcal I_x\big(\|\mathcal M_w^q\|_{L^j(Q_q)}^2\big)
                   \le C U g_s (l/s)^\alpha .
  \qquad}                                                           \tag{3}
$$
这里 $\mathcal I_x$ 在报告的范数之外。常数可依赖 $\alpha,T_*,j,\delta,C_0$。报告模型确实以余图为输入，不把它识别为原图报告在已知实色配对后的条件律。

为证 (3)，先给一张固定余图。设 $P_q(I)$ 为同一方向 $X$ 的有标号磁矩。按[外场标签路](../amplitude/source.md#把二荷窗的矩带入正场)，选出所有接场标签，按指定次序抽走，各付至多 $W$。剩下普通互配段可以全部撤场，再用 Ginibre 放大到全格。因此
$$
             0\le P_q(I)\le
         \sum_{D\subset I} W^{|D|} P_{\infty,0}(I\setminus D).
$$
任一实色表的绝对矩也以 $P_q(I)$ 控制，这里的绝对矩指期望后才取模，逐项改成第一色即可。令
$$
       c_s=s^3 g_s,\qquad
       R_n^q=\left(c_s^{-n}\sum_{I\in B^n}P_q(I)^2\right)^{1/2}.
$$
由[全格磁张量 (1)](../arm/moment.md#全阶与报告)有某个 $0<\epsilon<1/2$ 使
$$
       R_n^q\le\sum_{k=0}^n\binom nk
         (C W/a_s)^k C^{n-k}((n-k)!)^{1/2-\epsilon}
                \le C_1^n(n!)^{1/2-\epsilon}.
$$
固定阶估计恢复实色张量时至多多付 $2^{n/2}$。

记报告对 $\gamma$ 的密度为 $p_q$。由 Hermite 展开及超收缩，上述阶乘增益给 $p_q$ 的一切固定正矩。此论证适用于任意固定增大后的 $T_*$。故由[增剂后用高斯反超收缩](../arm/report.md#整盒报告的负矩)，$p_q$ 的一切固定负矩也有一致上界。

对另带一枚位置 $w$ 的实色磁矩，先按该外腿配偶分类。场端费用为 $m_w^q$，接第 $k$ 枚普通标签的费用至多为 $G^q(w,i_k)$，剩余表用 $P_q$，因为同一张带场图的第一色积在削弱后只减。于是
$$
 \left\|\mathbb E_q[S_w\otimes (U_B^{\rm mag})^{\otimes n}]
                      \right\|_{\rm HS}
  \le 2^{(n+1)/2}
       \left[m_w^q R_n^q
       +n\left(c_s^{-1}\sum_{y\in B} G^q(w,y)^2\right)^{1/2}
                                       R_{n-1}^q\right].
$$
$n=0$ 时不取末项。把此式乘 $T_*^{n/2}/\sqrt{n!}$，即为 $p_q\mathcal M_w^q$ 的第 $n$ 个 Hermite 分量的二阶上界。超收缩后可绝对求和。用 $p_q$ 负矩及 Hölder 处理分母和 $Q_q$，有
$$
      \|\mathcal M_w^q\|_{L^j(Q_q)}^2
          \le C\left[(m_w^q)^2+c_s^{-1}\sum_{y\in B}G^q(w,y)^2\right].
$$
代入 (2) 得 (3)。

例如若在 $B$ 内撤场后原图的复二点至少 $c g_s$，取 $L=I$ 及正确报告分布。未削弱图对 $S_w$ 的后验二次矩至少 $c' g_s$。只须用 $Y$ 在 $B$ 上的两个分量和除以 $s^{3/2}$ 作线性测试。与 $S_w$ 的内积均值至少 $c a_s$，自身的二次矩由 $G_\infty+W^2$ 的行和至多为常数。故以 $T_x$ 标记后，余图仍保有原后验二次矩的固定正比例的未归一质量至多 $C U(l/s)^\alpha$。
