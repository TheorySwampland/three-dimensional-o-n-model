# 固定图的短时间球谐定理

**研究稿，待复核。** 任意固定有限连通多重图，两个不同端点 $A,B$，$d\ge3$，各边取 $S^{d-1}$ 热核时间 $\epsilon\ell_e$，固定任意 $\ell_e>0$。写 $r$ 为电阻取 $\ell_e$ 时的有效电阻，$R=\epsilon r$，$h_n$ 为端点第 $n$ 阶归一带状球谐，$\lambda_n=n(n+d-2)$，$a=(d-2)/2$。

## 结论

存在 $\epsilon_0>0$ 使当 $0<\epsilon<\epsilon_0$ 时，同时对全部 $n\ge1$ 有
$$
       \boxed{\qquad
            h_{n+1}^{1/\lambda_{n+1}}
                         \ \ge\ h_n^{1/\lambda_n} .
           \qquad}                                                   \tag{1}
$$
两端间有两条不同的简单路时全严格，否则全取等。还成立[任意串并外接下的匹配替换](replace.md#判据)。长度可以在固定的正紧集上同时选取同一 $\epsilon_0$，见下文末节对零电流变化的说明。若只需固定一份长度，前两节即为证明。这里不要求图自身为串并图。

具体地，采用[横向行列式](metric.md#结论)的 $V$，有实轴一个固定宽度邻域上的解析偶函数 $Q_\epsilon$，在实轴上为实，满足
$$
 \begin{gathered}
        \log h_n=-R\lambda_n+ Q_\epsilon(w_n)-Q_\epsilon(w_0),
             \qquad w_n=2R(n+a),\\
       \boxed{\qquad Q_\epsilon(w)
                  =-a\log V(w)+O(\sqrt\epsilon) .\qquad}             \tag{2}
 \end{gathered}
$$
误差在整条实轴一致，任意固定阶导数亦然。于是对每个固定 $n\ge1$，
$$
      \frac{\log h_{n+1}}{\lambda_{n+1}}
               -\frac{\log h_n}{\lambda_n}
          =8a R^4(\lambda_{n+1}-\lambda_n)
                     \left(\sum_j\mu_j^2+O_n(\sqrt\epsilon)\right).
                                                                    \tag{3}
$$
这里 $\mu_j$ 是在图上去除整个电势区间以后的正谱，故严格性可从图本身读出。

## 将复电势展开传到全部阶

先固定一份长度。对[两端核](network.md)做[Abel 变换](abel.md#精确系数)。其在 $x=-1$ 的 Taylor 系数非负。确实在 $[-1,1]$ 上它可由[负实根乘积](transmit.md#任意阶)的多项式一致逼近，故从 $-1$ 起任意阶前向有限差分均非负，令步长趋零即可。整性也可直接固定两端在同一平面上，用角差的偶整周期函数下降到内积坐标。

设 $P(z)=z/(2\sinh z)$。有
$$
      B_K(z)=C_\epsilon (2R)^a e^{z^2/(4R)}
                          V(z)^{-a}(1+O(\sqrt\epsilon))              \tag{4}
$$
在一个固定宽度实轴邻域上一致成立。在 $\eta\le|\Im z|\le\pi+\eta/4$ 有把 $z$ 换成实部、再乘 $C_\eta e^{-c_\eta/\epsilon}$ 的模上界。列出与[并联证明](saddle.md)的衔接。

* 有界虚移用[复电势式 (1)](network.md#结论)。在 $x=\cosh z$ 坐标近 $[1,\cosh U]$ 的一小固定复邻域，$W(z)$ 是非零的解析振幅，在一附近按偶函数下降。实积分低端的截断仍用 $K$ 递增，离开主段用 $|1+\cosh z|=\cosh(\Re z)+\cos(\Im z)$ 和 $-1$ 处的正展开。与[有界虚移的 Gamma 积分](saddle.md#有界虚移)同样得到乘子 $(R/P(z))^a$。
* $u=\Re z\ge U$ 足够大时，沿[无界虚移的线段](saddle.md#无界虚移时的线段)取 $y=-1+e^{-s}(1+\cosh z)=\cosh z_s$。当 $s\le u/2$，用[复电势式 (1)、(2)](network.md#结论)。实轴附近的 $W(z_s)/W(z)$ 模至多 $C e^{Cs}$，与一相差至多 $Cs e^{Cs}$，由[一致有界的对数导数](metric.md#一致解析邻域)。离主段也有 $W(\Re z_s)/W(u)\le C e^{Cs}$。故展开 $\phi$ 到一次时仍有 $O(R/u)$ 的积分相对误差，另付 $O(\sqrt\epsilon)$ 的原相对误差。$s\ge u/2$ 按正展开取模，在 $Y=\cosh(3u/4)$ 处用 (1)，指数损失 $\exp(-c u^2/R)$ 足以吸收 $e^{Cu}$ 和 $R^{-a}$。负实部用偶性。

由于 $W(z)P(z)^{-a}=2^a V(z)^{-a}$，得到 (4)。再用[连续次数参数](short.md#连续的次数参数)的同一积分 $D(w)$，把常数换成 $C_\epsilon(2R)^a$，把振幅换成 $V^{-a}$。由其有界对数导数、外段指数上界，$D(w)=V(w)^{-a}(1+O(\sqrt\epsilon))$ 在稍小复带上一致成立。取 $Q_\epsilon=\log D$，即得 (2)。将 $F(x)=Q_\epsilon(\sqrt x)$ 在零处展开，用
$$
               F''(0)=a\sum_j\mu_j^2+O(\sqrt\epsilon)
$$
及 $w_n^2-w_0^2=4R^2\lambda_n$ 得 (3)。

## 严格性和外接

若只有一条简单路，旁支均在单点挂接，旋转后积分为常数，沿路热时间相加即可。否则 $S=\sum_e |d_e|>1$，$\sum_j\mu_j^2>0$。在每个固定紧区间 $[0,A]$，$F''>0$，因为主项的二次导数是
$$
                      a\sum_j \frac{\mu_j^2}{(1+\mu_j x)^2}.
$$
这里和以下每次先固定 $A$ 再取 $\epsilon$ 充分小。对 $w=\sqrt x\ge\sqrt A$，由[行列式的大参数式](metric.md#结论)，
$$
        (x-w_0^2)F'(x)-F(x)+F(w_0^2)
           =\tfrac12 a(S-1)w+O(\log(2+w)+w\sqrt\epsilon).
$$
因此从 $w_0^2$ 出发的割线斜率严格增，(2) 给出 (1)。$Q_\epsilon$ 在正半轴也严格减。满足 $w_{n+1}\le\sqrt A$ 的档上 $\log h_n$ 关于 $\lambda_n$ 严格凸；在 $w_n\ge\sqrt A/2$ 的档上割线斜率的导数至少为 $c x^{-3/2}$。故按[短时间的外接水平](short.md#外接所需的水平)，任何会破坏替换的峰必须有比较时间 $s\ge R$ 且高度至多 $e^{-c w_n}$，而部分和门槛一致为 $1-o(1)$，矛盾。

## 在正紧集上一致

现在各 $\ell_e$ 在同一 $[l,L]\subset(0,\infty)$ 内。电势和 $r$ 连续，$r$ 上下有界且离零。某些 $d_e$ 可以过零，故不能直接以非零电流的最小值选上段的常数。以
$$
                 v_i=\max_{e\ni i}|d_e|,\qquad
             B_i(u)=1+u v_i\quad(u\ge0)
$$
替代原来在 $D_+$ 上的共同倍率。$L_u$ 与对角阵 $\operatorname{diag}(B_i(u))$ 上下可比。下界先由与 $L_0$ 的比较得单位正底，再在 $uv_i\ge1$ 处用相应边的两个特征值。有限图重数有界，所有常数一致。矩阵的虚移导数仍有界，行列式模在相同窄带可比于 $\prod B_i(u)$。又每个边块对 $u$ 的导数条目至多 $C|d_e|$，以相应 $B_i(u)^{1/2}$ 从两侧除后至多 $C/u$，故
$$
            |\partial_u\log\det L_u|\le C/u .
$$
$\log g(d_e u)$ 本身及其导数与 $-|d_e|u$ 及 $-|d_e|$ 分别只差 $O(\log(2+u))$ 及 $O(1/u)$，包括 $d_e=0$。于是 (2) 所需的大参数界一致。

在[复电势估计](network.md#平移和截断)中，$\mathcal D_v$ 的附加项改成
$\sum_{i:uv_i\ge1}uv_i|w_i|^2$，截断时逐坐标积分，所得倍率正好仍能支付 $(\prod B_i(u))^a$。在高斯积分中以 $B_i(u)$ 替代 $1+u\mathbf1_{D_+}(i)$。每条边自身的误差权 $1+u|d_e|$ 不超过两个端点各自的倍率。由此 (1)、(2) 的复电势估计一致，后续 Abel 变换与 Fourier 移位没有新的图参数。最后 $S-1$ 连续严格正，主项二阶导数在有限 $x$ 区间上按行列式表达连续严格正，两者在紧集都有一致正底。因此 $\epsilon_0$ 可统一选取。此结论不包括边长比无界的任意拓扑，纯并联的[无比值限制](short.md)另用单核估计。
