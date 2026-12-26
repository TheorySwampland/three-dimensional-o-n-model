# 局部修正角中的独立高斯和涡线角

**研究推导，待复核。** 使用[局部修正](coat.md#定义)和[精确角表示](../lattice/maxwell.md#定理二分出-coulomb-自能)。本页在每个格距先送周期，再对任意长波尺度作比较。固定非负紧质量段，普通层或从其得到的单侧选族。$G_{\rm lat}$ 是无限格 Green 核，$G(x)=1/(4\pi|x|)$。

## 普通概率空间中的分解

在每层角律上写
$$
     \eta_x=\frac{(D G_{\rm lat}(\cdot-x),Y)}c,\qquad
     W_x=Z_x e^{-i\eta_x},\qquad
     Y^\perp=Y-cD\eta .
$$
无穷支撑配对按二范数定义，因为 $DG_{\rm lat}$ 平方可和且 $E YY^{\mathsf T}\le c I$。则 $\eta$ 为中心实高斯场，协方差 $G_{\rm lat}/c$，独立于整份 $(W,Y^\perp)$。记
$$
     W_{b,\epsilon}(x)=\epsilon^{-\Delta_b}W_x^b,\qquad
     \eta_x^\delta=(Du_x,Y)/c,\qquad
     K_\delta(x,y)=E\eta_x^\delta\eta_y^\delta
                                   =\frac{(Du_x,Du_y)}c .
$$
$u_x$ 用[截断势](coat.md#定义)。有
$$
 \boxed{\begin{aligned}
   E\prod_j W_{b_j,\epsilon}(x_j)
      &=\epsilon^{-\sum_j\Delta_{b_j}}H(q)
                                  &&(\textstyle\sum_j b_j=0),\\
      C_b^\delta(x)
      &=W_{b,\epsilon}(x)
            \exp\{i b\eta_x^\delta+b^2 K_\delta(x,x)/2\}.
 \end{aligned}}                                                     \tag{1}
$$
非中性矩为零。$W$ 不局部，未赋予其单独的空间反射正性。

**证明。** 对有限支撑实站表 $\xi$，指数改权
$\exp((D\xi,Y)-c\|D\xi\|^2/2)$
等价于角平移 $Z_x\mapsto Z_xe^{i\xi(x)},\ Y\mapsto Y+cD\xi$，由[角平移](parallel.md#梯度槽由角平移固定)。这使 $\eta_x$ 变成 $\eta_x+\xi(x)$，故 $(W,Y^\perp)$ 不变。截断到紧支梯度的逼近可用所有线性窗次高斯及 Cauchy–Schwarz。于是任意梯度配对联合高斯，且其指数矩在任意有界的 $(W,Y^\perp)$ 测试下因子化。取梯度的二范数闭包，得所称独立性和协方差。由 $Z_x=W_x e^{i\eta_x}$ 对中性词取期望就得到 (1) 第一式，第二式直接代入。

和[碰撞估计](smear.md#碰撞界)相同，$2\Delta_b<3$ 时 $W_{b,\epsilon}$ 也有局部随机分布聚点，各固定阶矩收敛的条件与该页相同。$W$ 的矩不含分离点处的 Coulomb 项，$C^\delta$ 则只恢复一份平滑的 Coulomb 项。事实上 $K_\delta$ 在各格距一致有界，在物理间距大于 $2\delta+2\epsilon$ 时正好等于 $G_{\rm lat}(x-y)/c$，因此
$$
          |K_\delta(x,y)|\le C_\delta(1+\epsilon|x-y|)^{-1}.
                                                                    \tag{2}
$$

## 相位选择

从现在起假定单位荷定标平台有严格正的下极限。由[正平台传递](inherit.md#参数和结论)，每个固定 $b$ 的
$\gamma_{\epsilon,b}=\sqrt{M_{\epsilon,b}}$
有一致正上下界。对固定层的 $U_b$，有
$$
      \Pi W_{b,\epsilon}=\Pi C_b^\delta=\gamma_{\epsilon,b} U_b ,
                                                                    \tag{3}
$$
$\Pi$ 表普通平移不变投影。特别 $U_b$ 对 $(W,Y^\perp)$ 可测。确实 $\epsilon^{-\Delta_b}e^{b^2G_{\rm lat}(0)/(2c)}Z^b$ 与 $C_b^\delta$ 都是 $W_{b,\epsilon}$ 乘一份独立的均值一因子。减掉 $W_{b,\epsilon}$ 后的平移平均在二范数中趋零，因为该因子在每层的中心化二点趋零，而 $W_{b,\epsilon}$ 在固定层有界。回到原角的[投影定义](decay.md#结论)即得 (3)。

记 $\widehat W_b=W_{b,\epsilon}\overline U_b$、$\widehat C_b=C_b^\delta\overline U_b$，二者均值为 $\gamma_{\epsilon,b}$。以 $d=\epsilon|x-y|$ 记物理距离，$2\Delta_b<3$。有
$$
   \left|E[(\widehat W_b(x)-\gamma_{\epsilon,b})
               \overline{(\widehat W_b(y)-\gamma_{\epsilon,b})}]\right|
       \le C_b
       \begin{cases}
             (\epsilon+d)^{-2\Delta_b}, &d\le1,\\
             d^{-1}, &d>1 .
       \end{cases}                                                  \tag{4}
$$
第一段见[碰撞界](smear.md#碰撞界)，第二段用
$E[\widehat W_b(x)\overline{\widehat W_b(y)}]
=e^{-b^2 G_{\rm lat}(x-y)/c} S_{\epsilon,b}(x-y)$
及[分离二点界](lock.md#从分离值控制更远处)。同样的估计也适用于 $\widehat C_b$。

## 长波的二范数近似

令 $L\to\infty$ 为物理长度，$r=L/\epsilon$，给定光滑紧支 $f$，简记
$$
    [D]_r(f)=\frac{\sqrt L}{r^3}\sum_x f(x/r)D(x).
$$
则有
$$
       \boxed{\quad
       [\widehat C_b-\widehat W_b]_r(f)
                 =i b\gamma_{\epsilon,b}[\eta]_r(f)
                         + O_{L^2}(C_{b,\delta,f} L^{-1/2}).
          \quad}                                                    \tag{5}
$$
常数与格距无关。$[\eta]_r$ 是独立于 $\widehat W$ 的高斯场，极限协方差为 $c_e^{-2}(f,G f)$。固定半径的选择不改变任何此尺度聚点。

先把 (5) 中的 $\eta$ 换成 $\eta^\delta$。按 (1) 展开，误差分为
$$
      i b(\widehat W_b-\gamma_{\epsilon,b})\eta^\delta,\qquad
      \widehat W_b\big(
       e^{i b\eta^\delta+b^2 K_\delta(0,0)/2}-1-i b\eta^\delta\big).
$$
由于独立性和 (2)、(4)，两项各自的共轭二点在 $d\le1$ 为 $O((\epsilon+d)^{-2\Delta_b})$，在 $d>1$ 为 $O(d^{-2})$。对第二项使用
$|e^{b^2 K_\delta(x,y)}-1-b^2K_\delta(x,y)|\le C_{b,\delta}|K_\delta(x,y)|^2$。
格上按物理体积元在 $d\le C_f L$ 求和，前段有界，后段 $O_f(L)$。乘 $\sqrt L$ 并作空间平均后方差至多 $C L^{-1}$。而 $\eta-\eta^\delta$ 的协方差在 $d>2\delta+2\epsilon$ 为零，其余处至多 $C_\delta/(\epsilon+d)$。故替换后的额外误差二范数仅 $O(L^{-1})$。$[\eta]_r$ 的协方差收敛用 $G_{\rm lat}(x)\sim1/(4\pi|x|)$ 及邻近对角的可积界，得到 (5)。

格距固定时，$C_b^\delta$ 与未经修正的定标角也有相同长波极限。其差乘 $\overline U_b$ 后的共轭二点在两球互离时严格为零，由 (3) 的均值及[梯度配方](coat.md#矩恒等式)在一侧或两侧使用即可。普通同点界依赖格距，在此处固定格距后不妨碍送 $L$。于是由[固定层全方差](variance.md#角长波的二阶矩不损失)，
$$
          \gamma_{\epsilon,b}^{-1}[\operatorname{Im}\widehat W_b]_r
             \ \Longrightarrow\ b\,\Phi_{\rm v},\qquad
    E\Phi_{\rm v}(f)^2=(\lambda_{\epsilon,t}-c_e^{-2})(f,G f)
$$
在该页的一般质量及所有固定有限组窗上成立。$\Phi_{\rm v}$ 是高斯场，按 (5) 除去独立高斯特征函数即可。实部中心化场趋零。此处固定格距时即使 $2\Delta_b\ge3$，常数容许依赖格距，结论仍成立。若 $w<1$，则[反射下界](parallel.md#结论)给 $\Phi_{\rm v}$ 非零。
