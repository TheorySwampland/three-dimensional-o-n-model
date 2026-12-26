# 真实磁通在每一段质量上都覆盖规范磁流

**条件定理，研究推导待复核。** 使用[真流三点与两磁腿投影](probe.md#结论)的一份共同极限。也可在其它已得欧氏协变、共同平面反射正性和同一投影等式的极限中使用本页，要求真空二点具有[线性谱上界](wave.md#结论)。记
$$
   F(u)=\int_{[0,\infty)} \frac{u^2}{u^2+m^2}\,d\sigma(m),\qquad
   \sigma([0,R])\le C(1+R),\qquad
   C_J=\frac1{16\pi^2 B_J},\qquad c_J=\frac{\pi^2 C_J}{2}
                                        =\frac1{32 B_J}.
$$
这里 $m$ 是质量，非质量平方。$F(|p|)\Pi_T(p)$ 是真空二点 Fourier 乘子，积分约定 $d^3p/(2\pi)^3$。

## 正余量

存在非负测度 $\eta$ 使
$$
 \boxed{\quad
       d\sigma(m)=\pi C_J\,dm+d\eta(m),\qquad
       F(u)=c_J u+
            \int_{[0,\infty)}\frac{u^2}{u^2+m^2}\,d\eta(m).
        \quad}                                                      \tag{1}
$$
所以每个非空开质量区间都带正质量。特别 $B_J\ge 1/(32F(1))$，不可能只有孤立质量或单独的 Maxwell 项。允许 $\eta$ 在零点有原子。

证明。$Z_0$ 是沿零轴反射的偶分量，令 $P_2$ 为反对称磁对投影。考虑正时间小点 $x$ 的向量 $(1-P_2)[Z_0(x)]$。由[投影等式](probe.md#结论)及横向平移，其 Gram 是真流法向核减去 $i\mathcal J_0$ 的法向核。按[模板二点](../radial/template.md#结论)，后者在两点位移为 $(t,y)$，$t>0,\ y\in\mathbb R^2$ 时为
$$
              C_J\,\frac{t^2-|y|^2}{(t^2+|y|^2)^3}.
$$
这等于
$$
     -\Delta_y\int_0^\infty
          \frac{e^{-m\sqrt{t^2+|y|^2}}}{4\pi\sqrt{t^2+|y|^2}}\,
                    \pi C_J\,dm .
$$
因而暂把 $\eta=\sigma-\pi C_J\,dm$ 当带符号测度，余 Gram 作横向 Fourier 变换得到
$$
     G_k(s+t)=
        \int_{[0,\infty)}\frac{|k|^2}{2E_k(m)}
                   e^{-(s+t)E_k(m)}\,d\eta(m),
     \qquad E_k(m)=\sqrt{|k|^2+m^2},\qquad s,t>0 .
$$
这些计算只用分离正时间，可先在 $m$ 有界处作变换，再用指数衰减和谱增长取限。$G_k$ 对 $k\ne0$ 连续。以任意有限个正时刻及共同的横向 Fourier 小窗检验 Gram，即每个 $k\ne0$ 的 $G_k(s+t)$ 均半正定。

固定这种 $k$ 及 $a>0$。在时刻 $a,a+1,\ldots,a+n$ 作任意系数的线性组合，得
$$
   \int |P(e^{-E_k(m)})|^2
             \frac{|k|^2 e^{-2aE_k(m)}}{2E_k(m)}\,d\eta(m)\ge0
$$
对一切多项式 $P$ 成立。加权测度有限，$m\mapsto e^{-E_k(m)}$ 在紧化半轴连续单射。多项式一致逼近任意非负连续函数的平方根，故加权测度非负。权在每个有限 $m$ 严格正，得到 $\eta\ge0$。积分 $\int_0^\infty u^2/(u^2+m^2)\,dm=\pi u/2$ 给 (1)。线性谱上界已排除旋度二次接触，因此从面间结论回到完整二点没有遗漏无穷质量点。

## 一个数的等价检验

以下每项均等价于 $\eta=0$，只要选取**一个**所示参数。

* 某个 $u>0$ 上 $F(u)=c_J u$。
* 某个 $t>0$ 上法向轴二点 $N(t)=C_J t^{-4}$。
* 某枚实光滑紧支窗 $v$ 有 $\operatorname{curl}v\ne0$，且
  $$
      E Z(v)^2
        = c_J\int |p|\,|\Pi_T(p)\widehat v(p)|^2
                                                \frac{d^3p}{(2\pi)^3}.
  $$
* 某个 $k\ne0$、$t>0$，横向 Fourier 法向核等于模板的值。

确实每份差都是对 $\eta$ 的严格正权积分。法向轴权为 $(1+tm)e^{-tm}/(2\pi t^3)$。窗权在所有有限质量处严格正，因为夹着横投影的 Fourier 变换在某个非空开集非零。

## 近取等的误差

令 $\epsilon=F(1)-c_J=\int(1+m^2)^{-1}\,d\eta(m)$。则
$$
      0\le F(u)-c_J u\le\max(1,u^2)\epsilon .
$$
任一固定有旋窗的方差差与 $\epsilon$ 两面可比，因为把窗权乘 $1+m^2$ 后在紧化半轴有正连续延拓，无穷处的值是 $\|\operatorname{curl}v\|_2^2$。在距离至少 $d>0$ 的实空间，二点核任一固定阶导数的差至多 $C_d\epsilon$，直接对 Yukawa 导数乘 $1+m^2$ 取上界。由反射 Cauchy，任一有固定正空带的近镜面上，真流单腿换成模板后与范数一的对侧向量配对误差至多 $C_d\sqrt\epsilon$。

若只测 $\delta=N(1)-C_J$，则对 $R\ge1$
$$
       \epsilon\le 2\pi e^R\delta+C'/R .
$$
第一项直接用 $m\le R$ 的正权，余项用 $\eta([0,R])\le C(1+R)$ 分部求和。取 $R=\frac12\log(1/\delta)$ 即给小误差下的对数控制。这里的 $C'$ 只依赖共同的线性上界。
