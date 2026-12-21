# 混合振幅有界的对数情形下普通桥的正容量

**研究稿，待复核。** 三维零场最近邻临界 XY 自由态，沿用[小盒数](cover.md)的普通链和先穷竭自由盒的约定。以下是带额外二点条件的推论，不假设四点满足 Wick 分解。

令 $L(r)=\log(2+r)$。假设对某 $0<\sigma\le1$，在所有尺度有
$$
 g(r)\asymp (1+r)^{-3/2} L(r)^{\sigma/2},\qquad
 \sqrt{K(re_1)}\asymp (1+r)^{-3/2} L(r)^{-\sigma/2}.                 \tag{1}
$$
对 $cR\le|a-b|\le CR$ 的任意两点 $a,b$，从 $a$ 到 $b$ 取一条普通桥，$\Gamma$ 为其不同访问点集。$R$ 可取二进数。记
$$
 A(t)=L(t)^{\sigma/2},\qquad
 m_R=R^3\sqrt{K(Re_1)}\asymp R^{3/2}/A(R)\asymp 1/a_R .
$$
定义正容量
$$
 C_+(F)=
   \sup_{\nu\ge0,\,\operatorname{supp}\nu\subset F}
     \frac{(\sum_x\nu_x)^2}{\sum_{x,y}\nu_xG(x-y)\nu_y},
 \qquad C_+(\varnothing)=0 .
$$
零测试不给贡献。

## 结论

任取 $\epsilon,\eta>0$，存在 $0<c_1<C_1<\infty$，使得以至少 $1-\epsilon$ 的渐近概率
$$
 \boxed{\quad
 c_1 m_R\le|\Gamma|\le C_1 m_R,\qquad
 c_1\frac{m_R}{L(R)}\le C_+(F)\le C_+(\Gamma)
                 \le C_1\frac{m_R}{L(R)}
 \quad(F\subset\Gamma,\ |F|\ge\eta|\Gamma|).
 \quad}                                                             \tag{2}
$$
这里的下界同时对所有指定比例的子集成立，包括看过路径后选择的子集。对给定的[首次穿越](crossing.md)层带，可再要求首次穿过以前在层带内访问的点集也满足 (2) 的容量界。上界的证据是按多个分辨率计格，故不要求容量的最优权均匀分布。

## 命中格的期望

固定 $M$，取 $\Gamma_M=\Gamma\cap(a+Q_{\lfloor MR\rfloor})$。对于 $R^{1/4}\le s\le R^{1/2}$ 的二进边长，用半开格盒划分格点，令 $J_s$ 为交到 $\Gamma_M$ 的格数。由 (1)，[小盒命中](ball.md)的 $W_s^{(R)}$ 一致有界。确实 $A\asymp A(R)$，$q_{\ell_s}^*\asymp A(s)^{-2}$，因为半径除以 $A$ 的任何固定幂对这里的对数只产生有界倍率。

在上述区间的全部 $s$ 有
$$
      \limsup_{\rm box}\mathbb E J_s \lesssim_M (R/s)^{3/2}.
                                                                    \tag{3}
$$
为包括靠近端点的格，取距较近端点为 $t$ 至 $2t$ 的格心，$64s\le t\lesssim_M R$。较远端距至少 $cR/2$。在[向外的折叠估计](ball.md#在盒外激活向外的折叠)中，两个远腿 $B(R)$ 可分别取 $B(\min(t,R))$ 和 $C B(R)$，因为局部折叠及两端估计都已逐腿保留距离。入边切开时同样取该端距离的一半作上界。故该格命中概率至多 $C_M(s/t)^{3/2}$。各壳格数为 $O((t/s)^3)$，按二进 $t$ 求和再加距某端不到 $64s$ 的有界个格即得 (3)。

## 容量上界不要求事先指定权

对 $\Gamma_M$ 上的任何概率权 $\nu$，用 (1)、位置比较及几何和，
$$
  \sum_{x,y}\nu_xG(x-y)\nu_y
       \gtrsim \sum_{s} A(s)s^{-3/2} \sum_{D\text{ 为 }s\text{ 格}}\nu(D)^2
       \gtrsim \frac1{m_R}\sum_s\frac1{J_s(s/R)^{3/2}} .
$$
$s$ 只遍历 (3) 的范围。第一式逐对使用 $x,y$ 同格必有 $|x-y|\le s$，故右边该对所付的全部尺度权之和至多为 $C G(x-y)$。每个 $s$ 上 $A(s)\asymp A(R)$。对倒数和再用 Cauchy–Schwarz，得到
$$
 \limsup_{\rm box}\mathbb E C_+(\Gamma_M)
       \lesssim \frac{m_R}{L(R)^2}
                 \sum_s(s/R)^{3/2}\limsup_{\rm box}\mathbb E J_s
       \lesssim_M \frac{m_R}{L(R)}.                                 \tag{4}
$$
由[六面截断](crossing.md#两种停止)，$\Gamma\ne\Gamma_M$ 的概率至多 $C/M$。先取 $M$ 足够大，(4) 和 Markov 不等式即给 (2) 的上容量界。

## 体积和能量

由[首次穿越 (3)](crossing.md)，可取 $c_2>0$ 使 $|\Gamma|\ge c_2m_R$ 且固定层带首次穿过前也至少访问 $c_2m_R$ 个不同点，所需失败概率任意小。总数上界在 $\Gamma_M$ 内由[有限桥 (3)](../../large-charge/finitebridge.md)给出一致四阶矩，结合相同截断即可。

令 $F_0$ 为 $\Gamma_M$ 中距两端都至少 $\delta R$ 的点。由[近腿 (1)](../../large-charge/nearleg.md)和普通单访，两个端点附近的点数期望至多
$$
    C\left(1+\sum_{s\le2\delta R} s^{3/2}/A(s)\right)
                         \lesssim (\delta R)^{3/2}/A(\delta R),
$$
其中求和取二进数。固定 $\delta$ 后与 $m_R$ 之比的上极限至多 $C\delta^{3/2}$。故取 $\delta$ 足够小，除去任意小的概率，可要求所有 $|F|\ge\eta|\Gamma|$ 的子集都满足 $|F\cap F_0|\ge\eta c_2m_R/2$。固定穿越层带本身已与两端分离。

最后证明
$$
 \limsup_{\rm box}\mathbb E\sum_{x,y\in F_0}G(x-y)
                      \lesssim_{M,\delta} m_R L(R).                 \tag{5}
$$
设 $s\le\delta R/64$ 为二进数，在任意交到 $F_0$ 允许位置的 $s$ 格及其邻格组成的扩大格内，记不同访问点数为 $N$。由普通一访和[两根远腿的三次矩](cover.md#先固定端点的一格三次矩)中的 (5)，
$$
 \begin{aligned}
 \limsup_{\rm box}\mathbb E N
       &\lesssim_{M,\delta} s^3 R^{-3/2}/A(R),\\
 \limsup_{\rm box}\mathbb E N^3
       &\lesssim_{M,\delta} (s^{3/2}/A(s))^3
                     (s/R)^{3/2} A(R)/A(s).
 \end{aligned}
$$
第二式是直接把 (1) 代入该文的 $b(R)/b(s)+\min(1,a_R/g(3s))$，对全部 $s$ 成立。故 $\limsup\mathbb E N^2\lesssim_{M,\delta} s^{9/2} R^{-3/2}/A(s)^2$。在 (5) 中按距离以二进 $s$ 分壳，距离至多 $s$ 的点对由这些扩大格计数，单位壳包含相同点。每壳费用至多
$$
 C_{M,\delta}(R/s)^3 s^{-3/2}A(s)\,s^{9/2}R^{-3/2}/A(s)^2
          =C_{M,\delta} R^{3/2}/A(s).
$$
因 $\sigma/2<1$，求和至多 $C_{M,\delta} m_R L(R)$。更远的点对直接用 $C_\delta a_R$ 和 $\Gamma_M$ 点数二次矩。由此得 (5)。在 $F\cap F_0$ 上取等权，分子至少为 $c_{\epsilon,\eta}m_R^2$，分母由 (5) 和 Markov 以高概率同时控制，故得 (2)。

以上为单份普通链，不涉及折叠真空中触面迹的分布。尚未从临界假设推出 (1)，也未将路径容量直接比较到删点后的正源方差。
