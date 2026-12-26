# 同一片的全对齐预测迫使可见磁谱底有原子

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，$b_R<\beta_\chi$，$R\to\infty$ 取整数，$m_R=m_{\rm ax}(b_R)$。要求
$$
               0<c_0\le Rm_R\le C_0,\qquad
             T_{b_R}(Q_R,\partial Q_{5R})\le C_1 .                 \tag{1}
$$
$T$ 是两组全钉扎的相对角曲率。第二项只用当温一个倍率，可以由[临界标准柱](../thermal/strip.md#较远标准柱)及 Rayleigh 比较得到。令 $H_l=\sum_{z\in\mathbb Z^2}G_{b_R}(l,z)$ 为整层点积和。取任意磁单位 $D_R>0$，假设对每个充分大的正整数 $s$，
$$
        H_{sR}/D_R\longrightarrow h(s)=
                        \int e^{-sE}\,d\lambda(E),
        \qquad 0<h(s)<\infty,\qquad
        M=\inf\operatorname{supp}\lambda>0.                         \tag{2}
$$
$\lambda$ 是非负测度。则
$$
                     \boxed{\qquad \lambda(\{M\})>0 .\qquad}        \tag{3}
$$
用[可见质量 (4)](limit.md#一个二阶矩与一个层谱检验)时，$D_R=X_R/R$，只要已知一对分离磁窗非零，(2) 对所有 $s>0$ 成立，$d\lambda(E)=(E/2)d\sigma(E)$ 只取有限部分。确实从原格 $\sigma_R$ 读 $H_{sR}$ 所乘的核为 $R\tanh(E/(2R))e^{-sE}$，在 $[c_0,\infty]$ 一致收敛到 $(E/2)e^{-sE}$。若另有欧氏协变，记磁点积的 Källén–Lehmann 测度为 $d\Sigma(E)$，即
$$
     G(x)=\frac1{4\pi |x|}\int e^{-E|x|}\,d\Sigma(E)\qquad(x\ne0),
$$
则 $d\lambda=d\Sigma/(2E)$，故 $\Sigma(\{M\})>0$，且 $\lim_{L\to\infty}4\pi L e^{ML}G(L)=\Sigma(\{M\})$。磁二点乘子在虚质量处有正的简单极点项，允许更高谱贴着该点。

这里没有用[平面小块的磁逼近](../thermal/visibility.md#一个精度的输入)、原流投影取等或热标假设。所得原子在**可见**谱底。若有 $M=\lim Rm_R$ 的独立识别，原子便位于实际质量。尚未把该原子全认作每个格距的层原子 $a(b_R)$ 所贡献的部分。

## 平面命中和全对齐

固定 $R,b_R$，令 $X=\sqrt2\,s^1$，时间取第一坐标，$D=\{0\}\times\{0,\ldots,R-1\}^2$。全角固定为零的条件记作 $+_D$，定义
$$
       u_n(z)=\mathbb E[X_{(n,z)}\mid +_D],\qquad
                          A_n=\sum_z u_n(z),\qquad n>k=5R .
$$
取 $Y=s_{\partial Q_k}$，置
$$
     W=\frac{p_{D\mid Y}(+_D)}{p_D(+_D)}-1 .
$$
[局部钉扎密度 (2)](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md#局部钉扎密度)的同一证明给 $|W|\le C(C_1)$。只须将内端从 $D$ 扩到 $Q_R$ 用 (1)。$W$ 均值为零，只读一个固定壳，与 $n$ 无关。由给定壳后的条件独立，
$$
                  u_n(z)=\mathbb E[W X_{(n,z)}]\ge0 .
$$
非负性用铁磁外场。由[各轴转移隙 (2)](threshold.md#谱的下限)，$u_n$ 在每个固定格距可和。局部角条件均指连续正密度版本，可先于自由盒计算再耗尽。给定有限组角的配分核也可从给定外邻点的局部 Gibbs 密度积分得到。

有
$$
                    \boxed{\qquad R\sqrt{H_{2n}}\le A_n.\qquad}      \tag{4}
$$
确实，对任一 $z,z'$，从 $(-n,z)$ 到 $(n,z')$ 的标记路必须命中时间零平面某一片 $D_i=D+(0,Ri)$，$i\in\mathbb Z^2$。按[空轴预测 (1)](../../../ising-to-o-n/work/continuity/predict-ward.md#一任意共同的观测集)或[整面命中 (3)](../thermal/visibility.md#从整面命中到一批局部向量)，每片的命中质量至多为两端在该片上的预测内积。用[任意角与全对齐 (1)](../../../ising-to-o-n/work/xy-cft/separated/outer.md#首次到达共同外点)的单标式及时间镜像，各因子逐点取绝对值后分别不超过 $u_n(z-Ri)$、$u_n(z'-Ri)$。于是
$$
       G_{b_R}(2n,z-z')\le\sum_i u_n(z-Ri) u_n(z'-Ri).
$$
全格可先对每一片使用命中不等式，路径极限的存在见[步列紧性](../thermal/window.md)。也可直接在有限自由盒使用，外边缺失时的全对齐读数由 Ginibre 补边放大到全格。先对全部 $z'$ 求和，再对 $z\in\{0,\ldots,R-1\}^2$ 求和，右端为 $A_n^2$，得到 (4)。

## 一个固定向量同时控制所有时间

对任意有限个 $n_i>k$ 及实数 $c_i$，
$$
         \left|\sum_i c_i A_{n_i}\right|^2
                  \le C R^2\sum_{i,j} c_i c_j H_{n_i+n_j-2k}.      \tag{5}
$$
说明右端取的是时间之和。在时间 $k$ 的反射空间内，用 $W$ 关于该面的镜像作第一向量，第二向量用 $\sum c_i X_{(n_i,0)}$。两者都在两个切向坐标按大方片 $B$ 平移求和后除以 $\sqrt{|B|}$。这两个向量的反射内积随 $B$ 耗尽趋于左侧绝对值内的和，第二向量的反射平方趋于右侧的二次型。所涉横向核在固定格距都可和。第一向量的反射平方至多为其普通二阶矩，由同一轴向隙和 $W$ 的有界性，这至多为
$$
              C\sum_{z\in\mathbb Z^2}
                 e^{-m_R(|z|_\infty-2k)_+}\le C' R^2 .
$$
这给出 (5)，常数独立于时间和个数。这里没有把平面和当作普通无限体积平方可积变量。

对 $c_i\ge0$ 联用 (4)–(5)，取 $n_i=Rs_i$ 并作 (2) 的极限，得
$$
     \boxed{\quad
       \left(\sum_i c_i\sqrt{h(2s_i)}\right)^2
               \le C\sum_{i,j}c_i c_j h(s_i+s_j-10).
                 \quad}                                             \tag{6}
$$
$s_i$ 充分大即可。只用一个固定的 $W$，避免了近似所有平面预测算子的要求。

## 排除没有原子的极限

在 $L^2(d\lambda)$ 取单位向量 $v_s(E)=e^{-(s-5)E}/\sqrt{h(2s-10)}$，$s$ 为充分大的整数。由谱底定义，
$$
           \sqrt{h(2s)/h(2s-10)}\longrightarrow e^{-5M}>0 .
$$
这是因为 $|v_s|^2d\lambda$ 集中到 $M$，任意固定 $\epsilon>0$ 时 $[M+\epsilon,\infty)$ 的份额由较短时间的有限指数矩和 $[M,M+\epsilon/2)$ 的正质量控制，指数趋零。如果 $\lambda(\{M\})=0$，则 $v_s\rightharpoonup0$。确实给定任一平方可积测试，先把足够小的端点邻域内的平方积分压小，余下部分用刚才的集中。

此时对任意 $N$，依次取充分大的 $s_1<\cdots<s_N$，使两两内积至多 $1/N$ 且上述比值都至少 $e^{-5M}/2$。在 (6) 中置 $c_i=h(2s_i-10)^{-1/2}$，即得
$$
                    e^{-10M}N^2/4\le C\left\|\sum_i v_{s_i}\right\|^2
                                             \le 2CN .
$$
$N$ 任意，矛盾。这证明 (3)。同一估计也限制了可用这些归一时间向量取得的两两近正交方向数，但没有排除原子以上立即出现连续谱。
