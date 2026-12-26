# 只看一对大磁荷之间的法向平均流

**条件定理，研究推导待复核。** 取[单点实验的内层极限](window.md#测度的读法)，$b=1$，正负两个端点的第二重坐标为 $0,e_1$。令 $F$ 是实一形式。输入只须该处的固定 $T$ 对数矩和配分比极限。下面给出一个仅用单点带荷读数的原点三次律判据。

写 $x=(z,x_\perp)$，$z=x_1$，取任一固定开柱
$$
     O=\{c<z<d,\ |x_\perp|<R\},\qquad 0<c<d<1,\quad R>0 .
$$
长度和半径都可任意小。取
$$
       p(x)=\log\frac{|x|}{|x-e_1|},\qquad
       v_*(x)=\frac1{4\pi}|\nabla p|\nabla p .
$$
它是[共形两点净流](../current/flux.md#结论)的单位均值。只用形如 $F=f(z,|x_\perp|^2)\,dz$ 的实光滑紧支窗，支撑在 $O$ 内。

## 两个单点检验

令 $A(s)=A(t,s e_1)$ 为任一固定参数原 GG 的真实连续磁密度费用，$G$ 为对应恒源压强，$Y$ 是两点带荷归一律下的真磁通。则
$$
 \boxed{\quad
 \begin{gathered}
     \lim_{T\to\infty}\limsup_{\rm in}
               |\mathbb E_q Y(F)-v_*(F)|=0
                              \qquad\text{对上述所有法向窗}\\
      \Longleftrightarrow\qquad
          \lim_{s\downarrow0} A(su)/A(s)=u^{3/2}
                                      \qquad(u>0).
 \end{gathered}
 \quad}                                                            \tag{1}
$$
除确定指数外，给定 $c_*>0$，置 $a_*=2/(3\sqrt{3c_*})$、$l_*=a_*/\sqrt{4\pi}$。固定任意一个 $\lambda>1$。则
$$
 \boxed{\quad
   G(H)\sim c_* |H|^3\quad(H\to0)
    \ \Longleftrightarrow\
    \left\{\begin{aligned}
        &\text{(1) 的法向流条件},\\
        &\lim_{T\to\infty}\Delta_{A,1}(T,\lambda)=2l_*\log\lambda .
    \end{aligned}\right.
 \quad}                                                            \tag{2}
$$
$\Delta$ 来自[同一对荷的距离比](axis.md#结论)，只用一对带荷配分在两个距离的负对数差。以上条件尚未在某个 GG 参数点验证。两点读数必须遍及足够大的倍率 $T$，仅给某一倍率子列上的匹配不能按下证得出全列结论。

## 从平均值到极小场

记 $\mathcal M_B=\arg\min E_B$，取该对单位反荷。对每个固定 $T$，由[对数矩公式](window.md#测度的读法)得
$$
      \min_{v\in\mathcal M_{B_T}} v(F)\le
      \liminf_{\rm in}\mathbb E_qY(F)\le
      \limsup_{\rm in}\mathbb E_qY(F)\le
      \max_{v\in\mathcal M_{B_T}}v(F) .                             \tag{3}
$$
确实对固定 $\alpha>0$ 用 Jensen，右上界可取
$$
        \alpha^{-1}
        \left[\max_v\{\alpha v(F)-E_{B_T}(v)\}+\min E_{B_T}\right].
$$
令 $\alpha\downarrow0$，极大场的任意聚点都属于 $\mathcal M_{B_T}$，由[实倾斜下紧性](spine.md#实倾斜)。反号同理。若 (1) 的右边成立，$B_T\to |\cdot|^{3/2}$。对这个极限，唯一极小场是 $v_*$。确实用[两点圆柱的通量](../match/summit.md#参考点对与外极限)逐层 Jensen，严格凸性给唯一。由[等紧变分极限](window.md#实际单点的第二重缩放)，$\mathcal M_{B_T}$ 中任何场均趋于 $v_*$，故 (3) 给 (1) 左边，甚至允许全部固定实 Schwartz 窗。

现在设 (1) 左边，取 $B$ 为 $B_T$ 的任一局部一致聚点。由 (3) 和等紧变分极限，对于每个允许窗有
$$
              \min_{\mathcal M_B}v(F)\le v_*(F)\le\max_{\mathcal M_B}v(F).
$$
而 $\mathcal M_B$ 紧且凸，凸性来自[有限部分 (3)](spine.md#允许测度集中)和开集上的对偶表示。若某个有限窗表不能同时取到所需值，在这组读数的有限维像中严格分离即违背上述区间，因为允许窗组成线性空间。由紧性，存在一份极小场同时满足全部读数。

## 柱内由法向恢复全部分量

将这份极小场按固定轴的 $O(2)$ 作用平均，空间向量按通常推前，散度不变。所得场仍是极小场，且法向读数不变。这里在变分空间内取平均，无需每个格距的晶格律具有连续旋转。记 $w$ 为该场与 $v_*$ 之差。它在 $O$ 内无散且 $O(2)$ 不变，$w_1=0$ 于 $O$，因为任意法向窗可先取轴向群平均。

任意光滑紧支向量窗的群平均有形状
$$
                f(z,|x_\perp|^2)\,dz+
                        g(z,|x_\perp|^2)x_\perp\cdot dx_\perp .
$$
对称面反射去掉环向分量，径向系数是光滑的，由在一条直径上的偶、奇分解即得。式中第二项是
$$
                \psi(z,x_\perp)=
                       -\tfrac12\int_{|x_\perp|^2}^\infty g(z,u)\,du
$$
的横向梯度。$\psi$ 仍是柱内紧支光滑函数，故用无散条件及 $w_1=0$ 得 $w$ 也湮灭第二项。这证明极小场在 $O$ 等于 $v_*$。

## 一阶变分给出幂次

在离轴线的一处小盒中，取
$$
              q=|v_*|=\frac{1}{4\pi|x|^2|x-e_1|^2}.
$$
$(p,q)$ 可作为两个局部光滑坐标。确实 $|x|,|x-e_1|$ 的梯度独立，而 $p,\log(4\pi q)$ 是两份对数距离的可逆线性组合。再取局部环角，使坐标值域为开长方体，$q$ 的值域为一固定开区间 $J\Subset(0,\infty)$。

在这个盒内加任意光滑紧支旋度乘实系数，散度和端部均不变。$B$ 只有至多可数个正数不可微，$q$ 取这些值只在体积零集上。$B$ 在所用有界段 Lipschitz，可在积分下一阶变分。由极小性，
$$
           \frac{B'(q)}{\sqrt{4\pi q}}\,dp
                        \qquad\text{在盒内为闭一形式}.
$$
此处只取分布意义。换到上述光滑坐标后，$\partial_q(B'(q)/\sqrt q)=0$。因此 $B'(q)$ 在 $J$ 上几乎处处是常数乘 $\sqrt q$。

对任意 $u>0$，$B(u\,\cdot)/B(u)$ 也是归一曲线族聚点，取原序列的 $T/\sqrt u$ 即可。因此同一论证对同一个柱、同一个盒和同一个 $J$ 仍适用。推回 $B$，在每个 $uJ$ 上都有 $B'(q)=c_u\sqrt q$ 几乎处处。交叠的区间常数相等，取一列相邻交叠、覆盖正轴的倍率即可。
由 $B(0)=0,B(1)=1$，得 $B(s)=s^{3/2}$。聚点任意，故 (1) 右边成立。

最后对 $B(s)=s^{3/2}$，由[单位对的极小值](../match/summit.md#参考点对与外极限)，$m_B(\lambda)-m_B(1)=2\log\lambda/\sqrt{4\pi}$。所以在 (1) 的任一条件下，[距离差 (5)](axis.md#统一距离差)给出
$$
            \Delta_{A,1}(T,\lambda)
             =\left(\frac{2\log\lambda}{\sqrt{4\pi}}+o(1)\right)
                                                T^3 A(T^{-2}) .
$$
故 (2) 右边恰为 $A(s)\sim a_*s^{3/2}$，与[共轭小源条件](../match/conformal.md#极限和命题)等价。

此处选择法向流的原因是它只需一次磁通插入。未要求条件二流、接触分解或整个带荷律预先匹配。在 (2) 的右边成立时，[一般大距公式](window.md#测度的读法)自动给任意有限中性多点表的完整三半次费用、实偏置和强缓增分布大偏差，速度 $L^3$。若 XY 侧另具备[单点多荷条件](../current/many.md#结论)且对应 $c_*$ 相同，这些实验的首阶对数及大偏差一致。
