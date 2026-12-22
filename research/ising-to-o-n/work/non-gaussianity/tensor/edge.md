# 两外腿的因子化与中间位置的正权上界

**研究稿，待复核。** 在[中心时间定理](pivot.md)的条件下，已有 $J_x(h,k)=\alpha p_x(h)p_x(k)$，$C_{xy}(h,k)=F(|x-y|)p_x(h)p_y(k)$。令 $G_y=G(|y|)$，$G_{xy}=G(|x-y|)$，并用
$$
                      A(r)=F(r)/(\alpha^2 G(r))\ge1
$$
表示[磁湮灭下界](radial.md#已有三点秩一时)的比。则
$$
       B_x(y,z;h)=
           \alpha^3 G_{xy}G_{xz}\,b_x(y,z)\,p_y(h)p_z(h).           \tag{1}
$$
$b_x$ 只依三点的相对位置，$y,z$ 对称。本页的 $b_x$ 是连续几何系数，和格点场定标 $b_R$ 无关。

## 相邻两个普通源变量

先取互不共线的三个位置。按[一正两负的源多项式 (2)](star.md#不需要高次时钟公式)，令普通源为 $Z(h)+\bar Z(k)$，两张窗表的系数可分别在右半平面。置 $p=p_x(k), q=p_y(h), u=p_z(h)$。未除因子的分母 $Q$ 为
$$
    Q=\alpha^2 q^2 u^2\big(p+2G_{xy}/q+2G_{xz}/u\big).
$$
分子 $P$ 除了 $8B_x(y,z;h)$ 都只用 $p,q,u$。固定实带号方向 $v$ 使 $p_y(v)=p_z(v)=0$，在 $h\mapsto h+{\rm i}s v$ 下 $Q$ 不变。若 $B_x(y,z;v)\ne0$，由 $\Re(P/Q)\ge0$ 的 $s^2$ 项要求 $\Re(-B_x(y,z;v)/Q)\ge0$。将全部源沿共同相位放大，$Q$ 的最高阶为五次，矛盾。再让 $s$ 趋于正负无穷，其一次项要求 $B_x(y,z;\cdot)$ 在方向 $v$ 上的导数除以 $Q$ 是实值全纯函数。次数不配，只能为零。因此 $B_x$ 是 $q,u$ 的二次齐次式。

上述测试可先取在与三点有共同分面的远处开球。在那里两种 $G$ 读数线性独立，因分离实解析性及 $G(0+)=\infty$。以两组固定的辅助窗作极化，可按分离核的实解析性把因子化传到全部分离普通点，系数在重合的同号窗中用分离积分取得。下文只在有分面时使用源的稳定性。

现在把 $y$ 处的 $\bar U$ 改为 $\bar Z$，相应分母 $Q_y$ 是
$$
     Q_y=q P_{xz}
             +2\alpha G_{xy}p\cdot\alpha u^2+4F(|x-z|)G_{xy} u ,
$$
其中 $P_{xz}$ 仅保留二荷 $U(x),\bar U(z)$。确实新普通标签与正源配对给首项，和 $U(x)$、一根负源作三点给次项，剩下的是与一根正源和两枚张量作四点累积量。含两枚张量的连通项不能有超过两根磁腿。

不要求三个普通源可隔着任意法向的格点镜面贴近三个中心。只在上述远处开球内取满秩测试表，令 $h$ 沿纯虚倍数的实方向变化，使 $u$ 固定而 $q$ 的虚部可以任意增减。始终有 $\Re(P/Q_y)\ge0$，分母无零用 Hurwitz 和最高次非零。沿两方向令 $|\Im q|\to\infty$，得 $[q^2]P/P_{xz}$ 是实值全纯函数，先在 $P_{xz}\ne0$ 的开集上使用。该常数由最高次定为 $\alpha$。单独 $y$ 被打满的项已给出 $\alpha P_{xz}$，故 $B_x$ 不含 $q^2$，同理不含 $u^2$。这证明 (1)。共线情况由连续性覆盖。

## 一族非负实权

定义对称核
$$
             H(y,z)=A(|y|)+A(|z|)-1-b_0(y,z) .
$$
对一切避开 $0$ 的非负光滑紧支密度 $\lambda$ 有
$$
              \mathcal P(\lambda)=\iint H(y,z)\,d\lambda(y)d\lambda(z)
                                                               \ge0. \tag{2}
$$
确实，在包含 $0$ 和密度支撑的球外远处取非负磁窗 $h$，在[源比 (1)](star.md#连续不等式)取 $k=h$、$dw(y)=d\lambda(y)/(G_y p_y(h))$。代入 (1) 和前两阶的因子式，两边同除 $\alpha^3$ 即得。该上界只对非负密度使用，无需把它扩成所有带号测试上的半正定核。

## 来自中心时间取等的零方向

取[壳条件 (1)](window.md#壳条件)的序列。现在可以用
$$
             g_s=\int G_y\,d\sigma_s(y),\qquad
             d\lambda_s(y)=G_y\,d\sigma_s(y)/g_s
$$
代替原来的 $L_s$ 及其归一化。事实上 $T_0(\sigma_s;h)=\alpha\int G_y p_y(h)d\sigma_s(y)\asymp_h g_s$，故 $L_s\asymp g_s$。在[壳平均的极限](pivot.md#壳平均的极限)中以 $L_s=g_s$ 取同样的疏子列，令 $\lambda^{(n)}=n^{-1}\sum_{i=1}^n\lambda_{s_i}$。则
$$
     \int A\,d\lambda_{s_i}\longrightarrow1,\qquad
                          \mathcal P(\lambda^{(n)})\longrightarrow0 . \tag{3}
$$
第一式来自 $c(h,h)=J(h)u(h)/p(h)$，其中 $u(h)=\alpha p(h)$、$J(h)=\alpha p(h)^2$，而
$$
    c_s(h,h)=\alpha^2 p(h)\int A(|y|) p_y(h)\,d\lambda_s(y).
$$
因为 $p_y(h)=p(h)+O(s)$，且 $A$ 非负，得到所称极限。由[中心 Cauchy 的取等](pivot.md#取等的强制性)，上界 (1) 型源比在 $w_n=n^{-1}\sum_i \sigma_{s_i}/g_{s_i}$、$k=h$ 时两边差趋零。将这个差除以 $\alpha^3$，就是 $\mathcal P(p_{\cdot}(h)\lambda^{(n)})$。用 $p(h)$ 替换 $p_y(h)$ 后仍趋零，因为 $A$ 的壳均值有界，且每对壳上 $|b_0|$ 的归一积分一致有界，后者由[有符号三次项的界](pivot.md#记号及统一界)和 (1) 给出。故 (3) 成立。只要保持该页 (3) 所要求的两壳误差，该结论对任何进一步的子列都成立。

对任何固定的、支撑离开 $0$ 的非负光滑概率密度 $\nu$，在 (2) 中用 $\lambda^{(n)}+\epsilon\nu$，先送 $n\to\infty$ 再送 $\epsilon\downarrow0$。得
$$
 \boxed{\displaystyle
     \limsup_n\iint b_0(y,z)\,d\lambda^{(n)}(y)d\nu(z)
                                            \le \int A\,d\nu .}     \tag{4}
$$
还可用 $\lambda_s+\nu$ 得到每个小壳上的一致上界。在两支撑分离时，(5) 型颜色误差给 $b_0(y,z)\ge-C/G_y$，因为用固定的远处磁窗时 $p_y(h),p_z(h)$ 均有正下界，且 $K_{0z}$ 一致有界。因此 $|b_0|$ 在 $\lambda_s\otimes\nu$ 下的积分一致有界。这也适用于把 $\nu$ 换为覆盖其小平移的另一固定光滑密度。
