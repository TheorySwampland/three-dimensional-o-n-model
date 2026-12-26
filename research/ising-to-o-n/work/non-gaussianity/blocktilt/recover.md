# 用局部高阶系数恢复任意一块的磁平方

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge3$，采用[偶周期磁化率端点](../../continuity/endpoint.md)和该温度的偶周期热力学极限。假设 W 和可积二荷纪录，取[独立余张量](../frequency/residual.md#等式)的共同子列。磁协方差 $G$ 允许任意正 Yukawa 混合。始终先在固定阶数、固定平滑窗上取格距极限。本页的增长阶数只在连续极限中使用。

## 结论

取正交颜色分块 $A\oplus B$，$a=\dim A,\ b=\dim B$ 均至少为一。置
$$
 T=\Pi_A-\tfrac ab\Pi_B,\qquad
 Q_A=\tfrac\alpha2\sum_{i\in A}{:X_i^2:},\qquad
 R_A=D_T+\tfrac ab Q_B=Q_A+E_T .
$$
则在任何开区 $O$ 内，
$$
              \boxed{\quad Q_A|_O,\ E_T|_O
                         \text{ 都是 }R_A|_O\text{ 的可测函数}.\quad}      \tag{1}
$$
具体地，给任意实 $u\in C_c^\infty(O)$，可只用该区 $R_A$ 的平滑窗的多项式在二阶范数下逼近 $Q_A(u)$。因 $s^\top T s=1-(1+a/b)|\Pi_B s|^2$，$R_A$ 的局部读数可用该区的 **$B$ 块真坐标** 实现。特别是只保留两根主动轴时，一根被动轴也够。

关键是用较高阶的局部多项式压低独立余项。单靠二次系数会留下余项局部平方的迹。增加次数后，纯余项受[次线性矩增长](cap.md#结论)控制，磁部分只留下二阶 Wick 项，其余部分靠空间平均消失。

## 一座小球

固定 $1<\rho<\sigma<3/2$，$G(x)\lesssim |x|^{-\rho}$ 于单位球内。按[内侧选尺 (2)](read.md#两份局部读数)取 $r\downarrow0$，
$$
             G(r s)\le s^{-\sigma}G(r)\qquad (0<s\le1).
$$
取光滑概率密度 $\eta$ 支在半径 $1/4$ 的球内，记 $d\mu(t)=\eta(t)dt$，
$f_{r,x}(y)=r^{-3}\eta((y-x)/r)$。在 $L^2(\mu)$ 上以核记算子，置
$$
   \lambda_r=\alpha\left\|G(r(s-t))\right\|_{\rm op},\qquad
          C_r(s,t)=\frac{\alpha}{\lambda_r}G(r(s-t)).
$$
因 $G$ 径向不增，下界用常数一作测试，上界用 $2\sigma<3$，可得
$$
   \lambda_r\asymp G(r),\quad
   C_r\succeq0,\quad \|C_r\|_{\rm op}=1,\quad
   \sup_s\int C_r(s,t)^2\,d\mu(t)\le C                              \tag{2}
$$
其中 $s$ 只取母球内的点。以下记
$$
   q_x=Q_A(f_{r,x})/\lambda_r,\qquad
   w_x=E_T(f_{r,x})/\lambda_r,\qquad
   M_x(z)=\frac{e^{zq_x}}{\mathbb E e^{zq_x}} .
$$

有与所选半径无关的常数及 $\gamma<1$ 使
$$
       \|w_x\|_p\le C p^\gamma,\qquad
        \sup_{|z|\le1/4}\|M_x(z)\|_2\le C,\qquad p\ge2.              \tag{3}
$$
说明首项的一致性。在新坐标中将 $G$ 换成 $G(r\,\cdot)/G(r)$，将二次读数除以 $G(r)$。在每个固定球内，新磁核一致地受 $C|\cdot|^{-\sigma}$ 控制，单位球外用径向单调性即可。所需[单侧预测 (1)](rotation.md#任意方向的单侧上界)和[永久式矩界](cap.md#两种矩代价)在此换元下同式成立。故[球冠证明](cap.md)中块内的二阶算子界与每次分面费用都可统一，用任意 $3\sigma/(3+\sigma)<\gamma<1$ 吸收对数。这一步对一对轴差先做，再用固定有限次线性组合。特别对每个固定 $L$ 有 $\sup_{r,x}\mathbb E e^{L|w_x|}<\infty$。

对 (3) 次项，设 $C_r$ 的正特征值为 $\theta_j$，则 $q_x$ 同律于
$$
        \tfrac12\sum_{i=1}^a\sum_j\theta_j(\xi_{ij}^2-1)
$$
其中 $\xi$ 为独立标准正态。由 (2) 及[中心化行列式](zero.md#行列式外的因子)，在 $|z|\le1/2$ 时配分和倒数一致有界，给出次项。

## 磁二阶项

以整个磁场为高斯空间。$M_x(z)$ 的常数项投影为一，奇数阶混沌为零。将它的二阶投影写成
$$
         M_x^{[2]}(z)=\sum_{l\ge1} z^l A_{x,l} .
$$
在上述谱表示中，二阶投影为
$\frac12\sum_{i,j}\frac{z\theta_j}{1-z\theta_j}(\xi_{ij}^2-1)$。确实每根独立标准正态换权后的二阶矩为 $(1-z\theta_j)^{-1}$，除以二来自 $\mathbb E(\xi^2-1)^2=2$。还原为场，得
$$
  \lambda_r A_{x,l}
   =\frac{\alpha}{2}\sum_{i=1}^a\iint
      {:X_i(x+rs)X_i(x+rt):}\, d\pi_{r,l}(s,t),                    \tag{4}
$$
其中 $\pi_{r,l}$ 为核 $C_r^{l-1}$ 配两份 $\mu$。$l=1$ 时为对角推前的 $\mu$。这在有限秩磁窗上由谱展开直接得到，再按二阶范数取限。$l=1$ 的 Wick 平方定义用 $G^2$ 局部可积，$l\ge2$ 时 $C_r^{l-1}$ 是 Hilbert–Schmidt 核。

$\pi_{r,l}$ 非负，且总量
$$
            c_{r,l}=(1,C_r^{l-1}1)_\mu\in[c_*,1]
$$
有统一正下界。事实上因核非负，可取非负的单位最大特征函数 $\phi$。由 $\phi=C_r\phi$ 及 (2) 得 $\|\phi\|_\infty\le C$，故 $\int\phi\,d\mu\ge1/C$，只留这份谱投影即得下界。于是对每个固定 $u$，
$$
    \sup_{l\ge1}
       \left\|\lambda_r\int u(x) A_{x,l}\,dx-c_{r,l} Q_A(u)\right\|_2
                                 \longrightarrow0 .                 \tag{5}
$$
确实先把 $s,t$ 固定，积分 $x$。由 Wick 公式，所得二阶量的内积只含紧盒上两份平移的 $G$ 的乘积。用 $G$ 的局部二阶平移连续性，在母球上一致得到趋向零位移的二阶收敛。再按 $\pi_{r,l}$ 的总量界平均即可。此论证也可先对磁场平滑，然后一致撤去平滑。

## 四阶以上

记 $M_x^{[\ge4]}=M_x-1-M_x^{[2]}$。对 $|z|,|\zeta|\le1/4$ 和 $d=|x-y|$ 有
$$
 \begin{aligned}
  |\mathbb E M_x^{[2]}(z)M_y^{[2]}(\zeta)|
                        &\le C\min(1,(r/d)^2),\\
  |\mathbb E M_x^{[\ge4]}(z)M_y^{[\ge4]}(\zeta)|
                        &\le C\min(1,(r/d)^4).
 \end{aligned}                                                       \tag{6}
$$
为证，定义两球间的核
$$
        B(s,t)=\frac{\alpha}{\lambda_r}G(x-y+r(s-t)).
$$
两球联合协方差的正半定性给 $\|B\|_{\rm op}\le1$。有 $\|B\|_{\rm HS}\le C\min(1,r/d)$。近处用 (2) 的缩放界及 $\eta$ 有界，远处 $d\ge2r$ 用 $G(d/2)\le (2r/d)G(r)$，后者因 $sG(s)$ 不增。

两球高斯积分给
$$
     \mathbb E M_x(z)M_y(\zeta)=\det(I-L)^{-a/2},\qquad
     L=z\zeta(I-z C_r)^{-1} B(I-\zeta C_r)^{-1}B^* .
$$
有限秩时是分块行列式，中心化项及两个对角配分均约去。一般情形用两球上同一批有限秩投影逼近，各协方差块在 Hilbert–Schmidt 范数收敛，$L$ 在迹范数收敛。联合指数用稍大盘的高斯矩即可传递。若在两个交叉块同乘 $s\in[0,1]$，$L$ 就乘 $s^2$。每个 $m$ 阶 Wick 投影间的内积恰乘 $s^m$，有限秩上按 Wick 公式即知，再由二阶收敛放开。因此上式常数一后的第一项 $\frac a2\operatorname{tr}L$ 正是 (6) 首行的配对。因 $\|L\|_{\rm op}\le1/9$ 且 $\|L\|_1\le C\|B\|_{\rm HS}^2$，行列式余项绝对值至多 $C\|B\|_{\rm HS}^4$，证得 (6)。

## 次数的选择

令
$$
    k=k(r)=\left\lceil C_0\frac{\log(1/r)}{\log\log(1/r)}\right\rceil,
                \qquad C_0>\rho/(1-\gamma)
$$
并取下式的 Taylor 系数，
$$
     V_r(u)=\lambda_r[z^k]\int u(x)
             \underbrace{e^{zw_x} M_x(z)}_{
            \exp(zR_A(f_{r,x})/\lambda_r)/\mathbb E e^{zq_x}}\,dx .
$$
这是只读 $R_A$ 的量，每次只需有限阶。固定 $r$ 下可按二阶范数用有限和逼近，因为光滑平移的读数在各固定阶范数连续。

将 $M_x$ 换成一的部分在二阶范数不超过
$$
    C_u\lambda_r\,\frac{(C k^\gamma)^k}{k!}
                 \le r^{(1-\gamma)C_0-\rho+o(1)}\longrightarrow0 .
$$
把 $M_x$ 换成 $M_x^{[\ge4]}$ 的部分，二阶矩至多是
$$
      C_u 16^k \lambda_r^2 r^3\longrightarrow0 .
$$
确实在 $|z|=1/4$ 上，$e^{zw_x}$ 有一致的二阶上界，且整组 $w$ 与整组磁场独立。对 (6) 的第二行取 $\zeta=\bar z$，积分 $x,y$ 后用 Cauchy 系数公式。最后用 $16^k=r^{-o(1)}$ 和 $2\rho<3$。

二阶投影部分中，可把 $e^{zw_x}$ 换成确定的 $m_r(z)=\mathbb E e^{zw_x}$。说明这里需要的空间平均。由[任意两块的最大相关 (1)](../../continuity/maximal.md#反射正性的任意块最大相关界)及 (3)，
$$
      |\mathbb E[(e^{zw_x}-m_r(z))
                  \overline{(e^{zw_y}-m_r(z))}]|
                          \le C\min(1,r/d).
$$
临界态的混合和各格面反射正性见[端点的选态](../../continuity/endpoint.md#定理)。$E_T$ 只需原张量和磁场的局部资料，在稍大的盒内用[平滑平方近似](../positive/mirror.md#张量余项的条件独立)，先取有界连续测试，最后用极限律的二阶逼近即可。因此上式可在连续律直接应用。乘 (6) 第一行，积分并取系数，二阶误差平方至多
$$
          C_u16^k\lambda_r^2 r^3(1+\log(1/r))\longrightarrow0 .
$$

写 $m_{r,j}=\mathbb E w_x^j/j!$。由 (3)，$\sum_j2^j|m_{r,j}|\le C$。于是 (5) 给
$$
           V_r(u)=b_r Q_A(u)+o_{L^2}(1),\qquad
                b_r=\sum_{j=0}^{k-1}m_{r,j} c_{r,k-j}.              \tag{7}
$$
这里 $b_r$ 只是本页的确定系数。对每个固定 $j$，
$$
    |c_{r,k-j}-c_{r,k}|
              \le\sup_{0\le t\le1}t^{k-j-1}(1-t^j)\longrightarrow0 .
$$
所以 $b_r=c_{r,k} m_r(1)+o(1)$。用 $m_r(1)\ge1$ 和 $c_{r,k}\ge c_*$ 即知可以除以 $b_r$。这证明 (1)。没有把 $z=1$ 代入磁场的行列式，所有系数误差只在固定小盘上估计。
