# 球内指数权的 Steklov 不等式

设 $N\ge2$，$B\subset\mathbb R^N$ 为开单位球，$S=\partial B$。先用通常体积 $dx$ 和面积 $dS$，不除以总量。给定任意 $q\in\mathbb R^N$，置 $w(x)=e^{q\cdot x}$。以下为研究推导，尚待复核。

**定理。** 对任意实 $F\in C^1(\bar B)$ 有
$$
 \boxed{\quad
       \inf_{a\in\mathbb R}\int_S w(F-a)^2\,dS
                    \ \le\ \int_B w|\nabla F|^2\,dx .
       \quad}                                                       \tag{1}
$$
系数一精确。任取 $e\perp q$，$F(x)=e\cdot x$ 时取等。特别地，若 $f$ 只在球面给出且关于欧氏弦长为一阶 Lipschitz，常数为 $L$，则
$$
             \operatorname{Var}_{\sigma_q}(f)\le \lambda_N(|q|) L^2,
 \qquad
 \lambda_N(|q|)=\frac{\int_B w\,dx}{\int_S w\,dS},\qquad
 d\sigma_q=\frac{w\,dS}{\int_S w\,dS}.                              \tag{2}
$$
确实，把 $f$ 以同常数延拓到整个欧氏空间后平滑，取极限即可。在[两点收缩](pair.md)中需要保留 (1) 的体内积分，单用 (2) 会丢掉一次平均。

## 不沿场轴对称的部分

令 $q=2t e_1$，$t\ge0$。取绕第一轴的正交群平均 $F_0$。$F_0$ 与 $F-F_0$ 在边界平方积分和体内梯度能量中分别正交。后者的边界均值为零。它满足
$$
              \int_B w|\nabla(F-F_0)|^2\ge \int_S w(F-F_0)^2 .
$$

先看关于垂直于 $e_1$ 的某个坐标 $y$ 为奇的光滑函数 $u$。在球内 $\operatorname{div}(w\nabla y)=0$，在球面 $\partial_n y=y$。写 $u=y v$ 作分部积分，
$$
            \int_B w |\nabla u|^2-\int_S w u^2
                     =\int_B w y^2|\nabla v|^2\ge0 .                  \tag{3}
$$
该证明对足够光滑的奇函数直接成立，$C^1$ 的情形由平滑逼近得到。

为从奇函数得到全部非轴对称部分，可逐个取过第一轴的超平面反射，投影到该反射的偶部。每次舍去的奇部与新函数关于上述两个二次型都正交。具体先对多项式操作，选取有限个这样的反射，使在次数不超过给定上限的空间里，它们的共同不动点空间等于轴对称子空间。有限性由维数递减得到，全部反射生成正交群。循环作这些正交投影，在轴对称子空间的正交补上，一轮乘积的范数严格小于一，因为保范向量须在每一步都是不动点。这里可以用体内带权平方范数。迭代极限正是 $F_0$，由 (3) 逐步相加即得所需结论。用多项式作 $C^1$ 逼近即可覆盖一般函数，例如先将 $F((1-\epsilon)x)$ 延拓到略大的球并截断，再用高斯平滑和 Taylor 多项式。

## 轴对称的边界算子

以下只需证轴对称函数的 (1)。设 $x_1=z$，令 $v=e^{tz} F$。则
$$
      \int_B w|\nabla F|^2
       =\int_B\big(|\nabla v|^2+t^2v^2\big)-t\int_S z v^2 .           \tag{4}
$$
先令 $t>0$。对于固定的边界值 $v|_S$，体内第一项由满足 $\Delta v=t^2v$ 的延拓达到最小。记这个延拓的 Dirichlet–Neumann 算子为 $D_t$。取 $S$ 上的均匀**概率**作内积，故其边界二次型乘 $|S|$ 才是 (4) 的能量。

记 $\nu=N/2-1$。第 $l$ 次球谐上的径向解为 $r^{-\nu} I_{\nu+l}(tr)/I_{\nu+l}(t)$，故
$$
           D_t|_l=l+t r_l,\qquad
           r_l=I_{\nu+l+1}(t)/I_{\nu+l}(t).                            \tag{5}
$$
这些公式可由分离变量和 $I$ 的幂级数直接得到。$r_l$ 正且随 $l$ 递减。确实 $r_l$ 是在 $N+2l$ 维球面上以 $e^{tz}$ 加权的 $z$ 均值。将维数增加二相当于乘 $1-z^2$，给定 $|z|$ 后的均值 $|z|\tanh(t|z|)$ 随 $|z|$ 不减。

记 $P_l$ 为第 $l$ 次带状球谐，$P_l(1)=1$，$d_l$ 为相应全体球谐的维数，$e_l=\sqrt{d_l}P_l$ 为轴对称部分的正交归一基。乘 $z$ 满足
$$
       zP_l=A_l P_{l+1}+B_l P_{l-1},\qquad
       A_l=\frac{l+2\nu}{2(l+\nu)},\qquad B_l=\frac l{2(l+\nu)}
                        \quad(l\ge1),
$$
且 $A_0=1,B_0=0$。二维时 $P_l(\cos\theta)=\cos(l\theta)$。对于
$g=e^{tz}|_S$，按此归一基记 $g_l=(g,e_l)$。球面指数积分给
$$
                g_l=\sqrt{d_l}\,\Gamma(N/2)(2/t)^\nu I_{\nu+l}(t)>0 .
$$
也可将 $P_l$ 用 Rodrigues 公式分部积分 $l$ 次，再用带权球面坐标积分。因为 $e^{tz}$ 本身在球内满足延拓方程，
$$
                           (D_t-tz)g=0 .
$$

## 出生死亡链

以 $v_l=(v|_S,e_l)=g_l b_l$ 为变量。令 $\pi_l=g_l^2$，暂不归一。共轭后的算子为
$$
 g_l^{-1}\big[(D_t-tz)v\big]_l
       = p_l(b_l-b_{l+1})+q_l(b_l-b_{l-1}),
$$
其中
$$
      p_l=tA_l r_l,\qquad q_0=0,\qquad
      q_l=tB_l/r_{l-1}=l+tB_l r_l\quad(l\ge1).
$$
最后一步是 Bessel 递推。非对角系数可直接从乘 $z$ 的两项递推读取，常数解给出对角元。特别 $\pi_l p_l=\pi_{l+1}q_{l+1}$。关键是
$$
 \boxed{\qquad
      (q_{l+1}-p_{l+1})-(q_l-p_l)\ge1 .
       \qquad}                                                       \tag{6}
$$
因为 $q_l-p_l=l-t(A_l-B_l)r_l$，而 $A_l-B_l$ 自 $l=0$ 的一开始非负不增，此后为 $\nu/(l+\nu)$。

在 $0,\ldots,M$ 截断，改 $p_M=0$，保留其余速率，仍满足 (6)。若 $b$ 是截断算子的非常数特征向量，特征值为 $\eta$，取相邻差 $a_l=b_{l+1}-b_l$。相减给
$$
 \eta a_l=p_{l+1}(a_l-a_{l+1})+q_l(a_l-a_{l-1})
            +[(q_{l+1}-p_{l+1})-(q_l-p_l)]a_l .
$$
边界处缺失项系数为零。在绝对值最大处读式即得 $\eta\ge1$。由有限维自伴谱分解并令 $M\to\infty$，
$$
 \sum_{l\ge0}\pi_l p_l(b_{l+1}-b_l)^2
     \ge \inf_a\sum_{l\ge0}\pi_l(b_l-a)^2 .                          \tag{7}
$$
此处 $\sum\pi_l=\|g\|^2$ 和 $\sum\pi_l b_l^2=\|v|_S\|^2$ 均有限，截断均值收敛。

对有限球谐和，(7) 左侧等于 $(v,(D_t-tz)v)$。一般光滑边界值可先截成有限和，(5) 给二次型收敛，右侧是 $\inf_a\|v-ag\|^2$，故仍有同一下界。按 (4) 正好得到 (1)。在 $t=0$ 直接按连续性取极限。横向线性函数在 (3) 取等，证毕。
