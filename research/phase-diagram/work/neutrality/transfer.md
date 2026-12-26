# 两条任意远的键之间的删键比较

**研究推导，待复核。** 用[删去整星](star.md)的三维最近邻 XY，$0<\beta\le\beta_c$，$\eta$ 是任意零场 Gibbs 态。记 $V_e=V(\{e\})$，$S_e(\theta)=\sin(\theta_x-\theta_y)$ 于定向键 $e=xy$。取任意两条不同的格边，定义只读参考态的数
$$
   \Omega(e,f)=\log
       \frac{\pi(e^{-\beta C_e-\beta C_f})}
            {\pi(e^{-\beta C_e})\pi(e^{-\beta C_f})}\ge0 .
$$
双重积分 Ginibre 协方差就给出非负性。则
$$
  \boxed{\qquad
     V_e\ge c_\beta\Omega(e,f)V_f
         \ge c'_\beta |\pi(S_e S_f)|^2 V_f .
  \qquad}                                                          \tag{1}
$$
这里没有沿一条从 $e$ 到 $f$ 的路反复乘局部常数。关键在于合并两枚方向相反的移荷误差，改成同一个正弦在重数相差二的位置相乘。这样只付一次 $\Omega$。

## 一个关于热响应的积分

先允许有限多处改成正紧区间中的边强 $J$。只把 $f$ 的边强 $J_f=J$ 乘 $t\in[0,1]$。沿用[单键微分](marked.md#用热导数代替有符号的角分部)，$h$ 是任意有限中性整数表，$b$ 是任意固定相位。以下证明
$$
     \boxed{\qquad
       \int_{1/2}^1\big(\partial_t\Phi_t(h)\big) D_{t,0}(f)\,dt
                               \le C D_b(h).
     \qquad}                                                       \tag{2}
$$
常数只读 $J$ 所在的正紧区间。对 $t\ge1/2$ 记
$$
       g(t)=\Phi_t(f),\qquad U(t)=P(t)D_{t,b}(h),
       \qquad u=\sin(h\cdot a-b/2),\quad c=\cos(f\cdot a),
$$
$P(t)$ 是两份配分比的积，$a$ 是半角。以 $[v,w]_t$ 表示[按重数分层 (3)](star.md#在同一张重数表上积分)的 Gram 内积再对层 $n$ 按 $t^n$ 求和，包含 $P(t)$。由单键微分的 (5) 及 $P'/P=J(g+\Re\Psi_t(f))$，有
$$
       P(t)\big(\partial_t\Phi_t(h)\big)D_{t,0}(f)
           =g(t)U'(t)+J(1-g(t)^2)U(t)-2J[u,c^2u]_t .               \tag{3}
$$
确实两个交项中的正弦相加为 $2u(2c^2-1)$。

记 $m_n$ 为 $u$ 在 $f$ 上重数 $n$ 的未改平方质量，故 $U(t)=\sum m_n t^n$。一端乘两次余弦，而后按相同重数的其余记录作 Cauchy，得
$$
 \begin{aligned}
      2J |[u,c^2u]_t|
           &\le \sum_{n\ge0}t^n\sqrt{(n+1)(n+2)m_nm_{n+2}}\\
           &\le \tfrac12\big(U(t)+t U'(t)+t^{-1}U'(t)\big).
 \end{aligned}                                                       \tag{4}
$$
最后只用算术和几何平均。$P$ 一致离零，$U,U'\ge0$，且 $U(1)=D_b(h)$，代回 (3) 积分即得 (2)。

特别在[标记点的选边](marked.md#选一条有热响应的边)中，直接将 (2) 限制到 $I$，利用 $\partial_t\Phi_t(h)\ge c a H$ 便能得该文 (1)。这条短证也处理所有总次数。

## 双重积分

现在令 $h=e$，相位零。改动前只把 $e$ 的强度乘 $s\in[1/2,1]$，写 $d(s)=D_{s,1,0}(e)$，两个参数依次为 $e,f$ 的乘数。对这个固定 $s$ 用 (2)。函数
$$
           A(t)=\partial_t\Phi_{s,t}(e)
                       =\beta\operatorname{Cov}_{\pi_{s,t}}(C_e,C_f),
           \qquad B(t)=D_{s,t,0}(f)
$$
分别在乘上两份参考配分比或参考和实际两份配分比后有非负系数幂级数。前者用[双角平方](../../../ising-to-o-n/work/infrared/sharpness/flow.md#平方恒等式)，后者用[正弦插入](../../../ising-to-o-n/work/ising-ii/chirality.md#双角展开)。全部配分比以 $s=t=1$ 为基点，都有统一正上下界。对两个非负不减函数用同向积分不等式，再将两份单独积分扩大到 $[0,1]$，得
$$
   d(s)\ge c\int_{1/2}^1 A(t)B(t)\,dt
                  \ge c'\left(\int_0^1 A(t)\,dt\right)
                           \left(\int_0^1 B(t)\,dt\right).
$$
最后一因乘 $\beta$ 是先在 $e$ 取 $s$ 后再删 $f$ 的代价，因此至少为 $V_f-V_e$。确实先按这两步改动的总代价大于等于直接删 $f$ 的代价。若 $V_f\le 2V_e$，由 $\Omega$ 一致有界已得 (1) 第一式。否则将上式对 $s\in[1/2,1]$ 积分。$\beta\int_0^1 d(s)\,ds=V_e$，而参考协方差在 $s$ 上乘配分比平方后也不减，故
$$
   V_e\ge c V_f \beta^2\int_0^1\int_0^1
            \operatorname{Cov}_{\pi_{s,t}}(C_e,C_f)\,dt\,ds
        = c V_f\Omega(e,f).
$$
这里对一条键单独降耦时可到零，所有比较只在两强度至少为原来一半时用 (2)。

## 从参考角流读出下界

先在有限自由图，设 $Z$ 是参考配分。给每条边 $k$ 记录重数 $n_k$，写
$$
    w_n=\prod_k\frac{(2\beta)^{n_k}}{n_k!},
    \qquad
    I_n(F)=\int F(a)\prod_k\cos^{n_k}(k\cdot a)\,da .
$$
$da$ 为乘积 Haar 概率。以下 $S_e,C_e$ 在半角中计算。由同一双角变换
$$
   \pi(S_e S_f)=
       2 Z^{-2}\sum_n w_n I_n(S_e S_f) I_n(C_e C_f).
$$
确实 $2\sin(e\cdot a)\cos(e\cdot b)$ 是两份物理角 $a+b,a-b$ 的边正弦之和，且各自正弦均值为零。由 Cauchy，
$$
 |\pi(S_e S_f)|^2\le
     \left(\frac{2}{Z^2}\sum_n w_n
                 \frac{I_n(S_e S_f)^2}{(1+n_e)(1+n_f)}\right)
     \left(\frac{2}{Z^2}\sum_n w_n
                    I_n(C_e C_f)^2(1+n_e)(1+n_f)\right).
$$
第一项不超过 $C_\beta\Omega(e,f)$，因为把 $s^{n_e}t^{n_f}$ 在单位方形积分给分母，而不带分母的平方和就是参考协方差。第二项一致有界。将 $1+n_e,1+n_f$ 用 $2^{n_e},2^{n_f}$ 上界，只须将这两条边同时加倍，配分比有界，余弦读数也有界。固定 $e,f$ 后送自由盒到全格，证明 (1)。
