# 单列上终点附近的时间与一访系数

**研究推导，待复核。** 取[停后有序矩](renewal.md)的设定。未动盒倍率趋于无穷，外端响应只除以实际均值。沿共同聚点，有
$$
                    \boxed{\qquad \lambda=\alpha h .\qquad}        \tag{1}
$$
按非负非零光滑紧支终点权 $f$ 把 $f(B)d\nu_R$ 归一成概率，取终点 $B$ 和空间时间测度 $\mathcal T_R$ 的任一共同局部弱极限。则几乎必然
$$
                     \mathcal T(B_\epsilon(B))>0
                                \qquad\text{对每个 }\epsilon>0 .    \tag{2}
$$
先证 (2)，只要一列壳上的二次矩。然后在普通磁算子上取时间衰减，不需要先把壳平均识别成一个指示函数。

## 可用的壳

取非负光滑概率窗 $\varphi$ 支在 $1<|z|_2<2$，置
$$
       \varphi_s(z)=s^{-3}\varphi(z/s),\qquad
       I_s=\int \varphi_s G,\qquad
       Z_s=\frac{\mathcal T(\varphi_s(\cdot-B))}{\alpha I_s}.
$$
取固定 $\rho<\rho'<3$，沿二进 $t\downarrow0$，在二进 $s\le t$ 中最大化 $s^{\rho'}\sqrt{K(s)}$，只用这些 $s$。由[局部再选择](../branch/range.md#将荷二上界从内侧传回原点)，对每个选定 $s$ 及充分大 $R$，半径 $sR$ 在指数 $\rho'$ 下二荷合格，常数统一。因而
$$
 \begin{gathered}
     I_s\asymp G(s)\gtrsim1/s,\qquad
     \int_{Q_{Cs}}G\lesssim_C s^3G(s),\qquad
     \sup_{u,y}\frac{(G k_u^{[s]})(y)}{I_s}\lesssim1,\quad
                     k_u^{[s]}(b)=\varphi_s(u-b),\\
     \sup_s\limsup_R \int f(B) Z_{s,R}^p\,d\nu_R<\infty
                                      \qquad(p\ge1\text{ 固定}).     \tag{3}
 \end{gathered}
$$
第一行由[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)、[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)及近处行和、远处单调性得到。$Z_{s,R}$ 仍用 $\alpha,I_s$，只把 $\mathcal T$ 换成 $\mathcal T_R$。将终点分入 $sR$ 级小胞，用[近端平滑矩 (1)](../interiorbox/envelope.md)于固定加厚胞，平滑指数可取大于 $\rho'$ 且小于三。固定倍比较及有限重叠后，第二行只须
$$
             \lim_R\frac{b_{sR}}{b_R I_s}
                  =\frac{\sqrt{K(s)}}{I_s}\lesssim1 ,
$$
这由 $K\le4\alpha^2G^2$ 给出。各扩胞的实际外端权求和用[固定倍率 (2)](bound.md#固定倍率的准备)，没有逐胞把弱端权换成全格值。

## 在一个给定终点区排除零时间

在 $f$ 支撑之外留正余量，取连续非负紧支 $v$，支撑在所需开集 $D$ 内，在 $f$ 支撑的一个邻域内为一。以 $E_\tau=e^{-\tau\mathcal T(v)}$。对每个固定 $\tau>0$，在上述概率的任一极限中有
$$
            \liminf_{s\downarrow0}\mathbb E[Z_s E_\tau]
                                     \ge\tfrac12\mathbb E E_\tau .   \tag{4}
$$
这是[同图时间衰减 (6)](../interior/equality.md#在同一份削弱图上作三角)，为说明单列情形，给出各输入。固定 $s$，取磁窗 $k_x(b)=N^{-1}\varphi_s((x-b)/R)$，用速率 $\tau v(z/R)/m_R$ 读[随机根闭迹 (3)](../interior/damping.md#二点和一访)，余半径记为 $p$。取
$$
        A_x=F_{x k_x}/g_R,\qquad
        B_x^p=U_x^p(k_x,k_x)/(2 b_R g_R).
$$
由[普通内窗 (4)](source.md#磁链及内窗)及平移窗紧族逼近，$A_x\to I_s$ 在紧集一致，$B_x^1\to\alpha I_s^2$ 在空间平均绝对误差下成立。另有 $B_x^1\le C I_s^2$，常数不随所选 $s$ 变化，格点门槛可依 $s$。确实用 Ginibre 恢复至全格再共同平移所有位置，故全格逐点与空间平均相同，后者按固定 $s$ 趋于 $\alpha I_s^2$。于是
$$
   \lim_{s\downarrow0}\limsup_R\frac1N\sum_{x/R\in A}
            h_R(x)\frac{B_x^1-\mathbb E_p B_x^p}{I_s^2}=0            \tag{5}
$$
对任意固定有界区 $A$ 成立。这里 $\mathbb E_p$ 只平均随机削弱图。先去掉 $h_R$。用 $1-e^{-r}\le r$，上界只需同一条普通内桥在 $x$ 的一枚标记和另一枚乘 $v$ 的标记。极限只用[无序两标记 (1)](../branch/order.md#时空占据测度)，该式由[普通磁链 (7)](../branch/chain.md#实际时间的幂)给出，宽指数适用。改图与全格用[近链比较](pair.md#未带外端与带外端的近链)及所引 (7) 证明中的高矩，固定 $s$ 后窗依一枚标记平移也可由连续乘积测试逼近。故去掉 $h_R$ 后上极限至多
$$
  2\tau\alpha^2 \int_A\int G(u-y)
                 \frac{(G k_u^{[s]})(y)}{I_s}v(y)\,dy\,du .
$$
可先以较大的方盒代替 $A$。分式由 (3) 一致有界，在 $y\ne u$ 时趋零，故积分趋零。用 $B_x^p\le B_x^1\le C I_s^2$ 及[弱响应的一致可积性](source.md#由时长反向控制外端权)恢复 $h_R$ 得 (5)。

最后，逐份图有
$$
       2 U_x^p(w,k_x)g_R A_x
                   \ge F_{wx}^p U_x^p(k_x,k_x),\qquad
                      F_{wx}^p/\bar h\le h_R(x).
$$
按 $f(x/R)$ 平均，(5) 允许将右侧的 $B_x^p$ 换成 $\alpha I_s^2$，并保留实际的 $F_{wx}^p/\bar h$。用同一根闭迹公式把两边换回加权的普通桥，左侧的 $f(x/R)$ 换成 $f(B)$ 只付 $o_s(1)$，由壳一次矩即可。即得 (4)。

若 $\mathcal T(v)=0$，则在所有充分小的壳上 $Z_s=0$，门槛只依 $v,f$。因而由 (3)、(4)，
$$
     \tfrac12\mathbb E E_\tau
          \le C_f\big(\mathbb E[
              E_\tau^2\,\mathbf1_{\{\mathcal T(v)>0\}}]\big)^{1/2}.
$$
送 $\tau\to\infty$ 得 $\Pr(\mathcal T(v)=0)=0$。故 $\mathcal T(D)>0$。对每个有理开球 $D$ 和紧支于其中的可数正窗作此论证。若原来终点支撑较大，只需乘入这些更小的测试再归一，即得 (2)。

## 只用有界区的普通算子

取有界开球 $D$ 和紧支于其中的非负光滑 $f$。在 $L^2(D)$ 上令
$$
       C=G_D,\qquad Q_\tau=\tau\alpha C(I+\tau\alpha C)^{-1}.
$$
$C$ 有界、自伴、严格正，见[普通质量核](../clock/laplace.md#一个紧自伴算子)。记 $\nu$ 为未归一的共同极限。[有序矩 (2)](renewal.md)给
$$
   \int f(B)e^{-\tau\mathcal T(D)}\,d\nu
             = \int_D f h-\frac1\alpha\int_D\lambda Q_\tau f .
                                                                    \tag{6}
$$
先在原点附近，$j$ 阶矩除以 $j!$ 为
$\alpha^{j-1}\int_D\lambda C^j f$，$j\ge1$。因 $G$ 局部行和有界，右侧至多指数增长，故 (6) 成立。球边界的时间为零，由一访密度。为沿正实轴延拓，取整数 $k$ 使 $C^k:L^2(D)\to L^\infty(D)$ 有界。例如 $G$ 在 $D-D$ 上属于 $L^{4/3}$，两次 Young 使 $k=2$ 足够。将 $Q_\tau$ 写成前 $k-1$ 项多项式加 $C^k$ 乘一个局部全纯的 $L^2$ 算子，即可与 $L^1$ 密度 $\lambda$ 配对。故右半平面的解析延拓有效。

由[普通桥的时间律 (1)](../branch/time.md#半群与位置)，$Q_\tau$ 保持非负性，且
$$
          C1-Q_\tau C1=C(I+\tau\alpha C)^{-1}1
                              =(\tau\alpha)^{-1}Q_\tau 1\ge0 .
$$
因 $C1$ 在球上有正的上下界，$Q_\tau$ 在 $L^\infty$ 上一致有界。由谱演算 $Q_\tau f\to f$ 于 $L^2$，故也可配任一 $L^1$ 密度取极限，用截断即可。由 (2)，(6) 左边趋零，遂得 $\int f h=\alpha^{-1}\int f\lambda$。任取球和测试就证明了 (1)。

另外，沿 (3) 选出的壳总能进一步取子列使 $Z_s$ 的算术平均在 $L^2$ 趋于一。[有序矩的前两阶](renewal.md)及 (1) 给一次矩趋一，固定外壳后令内壳趋零，交叉矩趋于外壳的一次矩，方法是将后标记用 $\varphi_sG/I_s$ 作近似恒等，反序项由 $1/I_s$ 消去。递归选壳、用 (3) 支付对角即可。这个结论涉及实际时间，尚不比较物理步列的首次入步与首次可见的壳时间。
