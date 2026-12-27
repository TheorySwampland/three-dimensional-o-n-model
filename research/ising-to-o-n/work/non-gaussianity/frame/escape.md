# 二荷比有下降时的大窗磁根

**研究推导，待复核。** 三维零场最近邻单位球面，任意固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度周期热力学极限 $\pi$。假设 W。这里用两次不同的放大。先在小窗的格距极限中放大该窗的支撑，再增加非负荷源。由此把两窗配对的损失传到只有大窗的一列实场。

## 结论

取二进 $r\ll s$，两端同为 $3/2<\rho<2$ 的宽二荷纪录，$G(i,j)=\pi[z_i\bar z_j]$，$z=X+\mathrm i Y$，$g_r=G(0,r e_1)$，$b_r^2=\pi[z_0^2\bar z_{r e_1}^2]$，$d_r=b_r/g_r$。取[双弱腿](../blocktilt/residue.md#结论)的共同子列，内端磁极限 $\mathcal G$ 有[向外正则半径](../blocktilt/horizon.md#结论)。令
$$
                d_s/d_r\longrightarrow\theta\in[0,1].
$$
取一份固定形状的非负非零光滑紧支大窗 $w$，按 $G(w,w)=1$ 归一，即 $w_i\propto w_0(i/s)$。写
$$
 \begin{gathered}
       m_w(t)=\pi_{2t X_w} X_w,\qquad
     m_w(t)/t=\int_{[0,\infty)}\frac{\nu_w(da)}{1+t^2a},
       \qquad \nu_w([0,\infty))=1,\\
      \Delta_s=1-\pi|z_w|^4/2=\int a\,\nu_w(da).
 \end{gathered}
$$
这里 $\nu_w$ 是[实场单窗谱](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)，非零原子由配分函数在变量 $t^2$ 的负实根给出，以根模倒数作质量并计重。下文不要求此测度在固定格距有有限支撑。

置 $c_\theta=1-\sqrt{1-\theta}$。若 $0<\theta<1$ 且满足[任意细分条件](../duplicate/interpolate.md#细分条件)，则可取 $c_\theta=0$。有
$$
 \boxed{\begin{aligned}
    \limsup \frac{m_w(t)}{t}&\le c_\theta
                      &&\big(\liminf t^2 g_s/g_r>0\big),\\
    \limsup\nu_w[0,H g_s/g_r]&\le c_\theta
                      &&(H<\infty\text{ 固定}),\\
    \theta<1&\quad\Longrightarrow\quad
                     \Delta_s\,g_r/g_s\longrightarrow\infty .
 \end{aligned}}                                                     \tag{1}
$$
例如 $\theta=0$ 或可细分且 $\theta<1$ 时，大窗自配谱的全部质量在 $g_s/g_r$ 单位下逃向无穷远。这里对**固定**大窗作结论，不需把两根外腿固定在离磁场有间隙的一侧。与[可变倍率](span.md#结论)相比，最后一式在所列前提下排除了有界而不趋零的乘积。三四分量可另用[内外亏损乘积](product.md#内外两尺度)。

## 固定倍率的平滑

固定一个非负光滑紧支概率密度 $\phi$。令 $f_x$ 为将 $\phi$ 以 $K r$ 作长度单位、以 $x\in Q_{Cs}$ 为中心取得的格胞概率窗，$K\ge1$ 先固定。令 $L_x=G(f_x,w)$，$V=G(f_x,f_x)$。则
$$
        L_x\asymp\sqrt{g_s},\qquad
         \lim_{K\to\infty}\limsup\frac{V}{g_r}=0 .                 \tag{2}
$$
第一式的常数与 $K$ 无关，因为 $Kr/s\to0$。上界由[普通增长](../twoplane/regular.md#结论)，下界可保留外窗中远离 $x$ 且有正底的一小块，用分离磁核紧集正底。第二式中先固定 $K$，$V/g_r$ 趋于
$$
           \iint\phi(u)\phi(v)\,\mathcal G(K|u-v|)\,du\,dv .
$$
对角可用 $C_K|u-v|^{-\rho}$ 作去尾。$\mathcal G$ 是正 Yukawa 混合，单调且在无穷远趋零，$\mathcal G(|u-v|)$ 可积于上述支撑，故得 (2)。

对各个 $x$ 考察
$$
           Z_x(y)=\pi\exp\{y z_{f_x}/L_x+\bar z_w\}
                      =\sum_{j\ge0} l_j(x)y^j/j! .
$$
这里 $l_0=l_1=1$，$0\le l_j\le1$。则对每个固定 $K$ 有
$$
      l_2(x)\to\theta,\qquad
      l_j(x)\to\theta^{\binom j2}
          \quad(j\ge2,\ \text{可细分时}) .                           \tag{3}
$$
收敛对整个 $x$ 盒一致。事实上在任意一列 $x$ 上，删掉 $x+Q_{\epsilon s}$ 内的 $w$，余窗仍有相同两侧的根势界。删后先用剩下的根势 $G(x,\cdot)$ 归一。整个 $f_x$ 支撑上它趋于一，因其余外点在固定紧壳中。在 $x$ 为原点的坐标内，对每个固定 $K,\epsilon$，二次用[微观荷与远窗 (3)](../blocktilt/pairwise.md#结论)，细分时另用[三尺度相乘的推论](../duplicate/interpolate.md#细分条件)。改用与 $f_x$ 的配对值归一只差 $1+o(1)$。

被删部分在 $L_x$ 中的占比至多 $C\epsilon^{3-\rho}$，由 $K r=o(s)$ 和外尺度格胞核的幂界。对任意固定 $j$，在 $l_j$ 的分子中相应增量至多 $C_j\epsilon^{3-\rho} L_x^j$。展开被删窗及余窗，用[同号标签的比较](orient.md#同号端撤场)逐腿计费即可。送 $\epsilon\downarrow0$ 得 (3)。

## 大荷源下剩下的一次系数

若 $\theta<1$，对 $y>0$ 有
$$
          \limsup\sup_x\frac{\log Z_x(y)}y
              \le 1-\sqrt{1-\theta}
                           +\frac{\log(1+y\sqrt{1-\theta})}y .      \tag{4}
$$
由[根表](response.md#根表)，模倒数的平方和是 $\delta=1-l_2(x)$，每一项不超过 $\sqrt\delta$。故
$$
      y-\log Z_x(y)
        \ge y\sqrt\delta-\log(1+y\sqrt\delta)
$$
用到 $[u-\log(1+u)]/u^2$ 递减。这给出 (4)。若可细分，则令格距趋零后，$Z_x(y)$ 一致趋于
$$
                      \sum_{j\ge0}\theta^{\binom j2} y^j/j!.
$$
给定任意 $\alpha>0$，第 $j$ 项的 $\theta^{\binom j2}\le C_\alpha\alpha^j$。故对数除以 $y$ 后在 $y\to\infty$ 时趋零。于是无论是否细分，
$$
             \limsup_{y\to\infty}\ \limsup\sup_x
                         y^{-1}\log Z_x(y)\le c_\theta ,
$$
而且 (4) 或改进后的上界在送 $y$ 之前就不依赖 $K$。

## 回到原实场

按[两窗的实场比较 (1)](response.md#对数差)，在任意 $t>0$，
$$
    \frac{\pi_{2t X_w} X_{f_x}}{t L_x}
       \le \frac{\log Z_x(y)}y+\frac{y V}{2t^2 L_x^2} .
$$
设 $\liminf t^2g_s/g_r>0$。先令格距趋零，保持 $K,y$ 固定，随后在右端的上界中先令 $K\to\infty$，由 (2) 去掉末项，最后才送 $y\to\infty$。

明确说明对左端的平均。将上式两边乘 $w_x L_x$ 再求和，所用新窗为 $\widetilde w=\sum_x w_x f_x$，其与 $w$ 的一次范数差至多 $O(Kr/(s\sqrt{g_s}))$。由[单腿上界](../spur/field.md#一侧荷源)，对任一所涉 $i$，
$$
      0\le t^{-1}\pi_{2t X_w} X_i\le G(i,w)\lesssim\sqrt{g_s}.
$$
因此 $\sum_x w_x L_x=G(\widetilde w,w)=1+o(1)$，左端求和后为 $m_w(t)/t+o(1)$，对 $t$ 一致。按上述次序给 (1) 首行。

对任意固定 $\alpha>0$ 取 $t^2=\alpha g_r/g_s$。此时 $m_w(t)/t\ge\nu_w[0,H g_s/g_r]/(1+\alpha H)$。最后送 $\alpha\downarrow0$ 得第二行。故 $\liminf \Delta_s g_r/g_s\ge H(1-c_\theta)$，送 $H\to\infty$ 即可。
