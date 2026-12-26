# 冻结齐次模型的单极长程序与刚度等价

**研究推导，待复核。** 在全齐次标准模型的冻结端，可补上[磁通正下界](stiffness.md)的逆向。保持三维普通立方格，令紧链角为零，$c>0$ 固定。每个面只有整数通量 $2\pi n_e$ 和二次 Maxwell 权。采用对偶自由盒耗尽。以下证明依赖邻近研究中[镜像质量层](../../../ising-to-o-n/work/infrared/barrier.md)、[两流解耦](../../../ising-to-o-n/work/continuity/decouple.md)和[红外二分](../../../ising-to-o-n/work/os/vector/infrared.md)的推导，补上替换单键权所需的正性与角流估计。没有使用 Villain 与普通余弦的临界普适性。

## 结论

每条边取 $V(t)=\sum_{j\in\mathbb Z}z^{j^2} e^{ijt}$，$z=e^{-1/(2c)}$。$Z_x=e^{i\theta_x}$，$G(x)=E Z_x\overline Z_0$，角律为 $\prod_e V((D\theta)_e)$。外单极按 $\partial n=q$ 约束，故两点为 $G(x)$。令
$$
       m=\lim_{r\to\infty}G(r e_1),\qquad
       w=\inf_{P u\ne0}
              \frac{E\langle n,u\rangle^2}{c\|P u\|_2^2},
$$
$u$ 遍历实有限支撑边表，$P$ 为到闭流的正交投影。则存在 $0\le\rho\le c$ 使
$$
 \begin{gathered}
   \lim_{R\to\infty} E\left(R^{-3/2}
        \sum_{x,i}h_i((x+e_i/2)/R)n_i(x)\right)^2=\rho\|P_T h\|_2^2,\\
      \boxed{\qquad  w>0\quad\Longleftrightarrow\quad
                         \rho>0\quad\Longleftrightarrow\quad m>0 .
                    \qquad}                                       \tag{1}
 \end{gathered}
$$
$h$ 为光滑紧支向量场，$P_T$ 为连续横向投影。若 $m=0$，还有对所有 $l\ge1$ 的平面和界
$$
       \sum_{y\in\mathbb Z^2}|E n_1(0)n_1(l,y)|
       \le B_1 G(2l e_1)+\frac{B_2}2
           \big(G((2l-1)e_1)+G((2l+1)e_1)\big)                    \tag{2}
$$
其中 $B_1,B_2$ 见下文。这个平面和证明本身不需要 $m=0$。

## 从余弦串联传递配对

在任一有限图上，用 $N$ 条强度为 $Nc$ 的余弦边串联取代一条边，内部顶点不共用。消去内角并使常数 Fourier 系数为一，剩余第 $j$ 个系数为
$$
             \big(I_j(Nc)/I_0(Nc)\big)^N\longrightarrow e^{-j^2/(2c)} .
$$
固定 $j$ 时只需将角乘 $\sqrt{Nc}$，用 $1-\cos t\asymp t^2$ 作 Laplace 极限，得 $Nc(1-I_j/I_0)\to j^2/2$。为见各阶一致收敛，$I_j(x)$ 在整数 $j$ 上对数凹，因为 $e^{-x}I_j(x)$ 是两独立 $\mathrm{Pois}(x/2)$ 之差的分布，而无内零对数凹列的卷积仍对数凹。后者可直接把位移矩阵的二阶子式相乘求和，Poisson 列由相邻比递减即可。因此 $I_j/I_0\le(I_1/I_0)^{|j|}$，大 $N$ 时串联系数受 $e^{-b_c|j|}$ 控制。

于是全部原顶点的角角色 Ginibre 比较、[逐颜色 Wick 及跨组配对 (1)、(2)](../../../ising-to-o-n/work/os/cluster.md#结论)由有限图的余弦结果传入。自由盒各角角色沿耗尽单调，给出平移与立方群不变的共同自由态。坐标及面对角反射正性也可直接从最近邻角权看出，过边时取非负 Fourier 核，过点和面对角时固定镜面角。可用对应对称自由盒族，因为已经有共同自由耗尽。整数流和角的反射配对如[整数面反射](cosine.md)，逐条系数换成 $z^{j^2}$ 即可。

写
$$
         j(t)=-\partial_t\log V(t),\qquad j_e=j((D\theta)_e).
$$
在[高斯 Poisson 表示](maxwell.md#定理一有涡线代价的-villain-权)中冻结即没有涡线因子，给定角时各 $k_e$ 独立。$Y_e=c((D\theta)_e-2\pi k_e)$ 的条件均值为 $j_e$。于是
$$
   E e^{\langle u,j\rangle}\le E e^{\langle u,Y\rangle}
                       \le e^{c\|u\|^2/2},\quad
   E j_e j_f= b\,\mathbf1_{e=f}-E n_e n_f,\qquad
                   b=E j'((D\theta)_e).
                                                                    \tag{3}
$$
指数上界由实扭转配分至多零扭转给出。$n$ 的实指数也由高斯支配，且 $E\langle n,u\rangle^2\le c\|Pu\|^2$。在有限自由盒，这可在闭整数流格上完成平方并作 Poisson 求和，平移后的高斯格和不超过中心值；再以无限格投影距离放大。沿耗尽所有固定局部矩均可用角源导数取得。

## 三重积带来的镜像不等式

用下列乘积而非串联的发散边强，
$$
       V(t)=\text{常数}\prod_{j\ge1}(1+\alpha_j\cos t),\qquad
       \alpha_j=\frac{2z^{2j-1}}{1+z^{4j-2}}\in(0,1),\qquad
       B_i=\sum_{j\ge1}\frac{\alpha_j^i}{1-\alpha_j^2}
              \quad(i=1,2).
$$
$B_i$ 对每个固定 $c$ 有限。为证乘积，取
$P(w)=\prod_{j\ge1}(1+z^{2j-1}w)(1+z^{2j-1}/w)$。
$P(z^2w)=z^{-1}w^{-1}P(w)$，故其 Laurent 系数满足 $p_{l+1}=z^{2l+1}p_l$，得到所写公式。

在有限对称自由盒沿穿键镜面折叠，记 $s_x^\pm$ 为两侧一对单位圆自旋，$J$ 是正九十度旋转。置
$$
          U_x=(s_x^++s_x^-)/2,\qquad V_x=-J(s_x^+-s_x^-)/2 .
$$
此处有下标的 $V_x$ 为向量。写 $U_x=c_x n_x$、$V_x=\varepsilon_x s_x n_x$，其中 $c_x,s_x\ge0$，$c_x^2+s_x^2=1$，$n_x$ 为单位向量。独立先验给定 $c_x,s_x$ 及 $n_x$ 两坐标模后，所有坐标符号和 $\varepsilon_x$ 均独立公平。此节的 $s_x$ 不带上下号时仅指长度。给定一个成对的内部键 $e=(x,y)$，两侧同向角差为 $t_+,t_-$。记 $w=n_x\cdot n_y$、$p=c_xc_y+\varepsilon_x\varepsilon_y s_xs_y$。则
$$
  (1+\alpha\cos t_+)(1+\alpha\cos t_-)
          =(1-\alpha^2)+2\alpha w p+\alpha^2(w^2+p^2).
                                                                    \tag{4}
$$
因此在固定长度和坐标模后，各个符号单项式有非负系数。穿镜面键 $b$ 从负到正，它的各权只依赖 $c_x$，$j_b$ 是 $U_x\cdot V_x$ 乘非负函数。令 $W\ge0$ 是任意各点 $U,V$ 的坐标平方的有界函数。对任一对点 $x,y$，
$$
       E(j_b U_x\cdot V_y W)\ge0 .
$$
即使预先删去某一对 (4) 的因子，未归一积分的同一正性仍成立。恢复它时该积分至少乘回 $1-\alpha^2$。

定义 $r_x=s_x^+\cdot s_x^-$，$O_{xy}=U_x\cdot V_y+V_x\cdot U_y$。由镜像奇部及
$$
\begin{aligned}
   \tfrac12(\sin t_+-\sin t_-)&=U_x\cdot V_y-V_x\cdot U_y,\\
   \tfrac12\sin(t_+-t_-)&=(U_y\cdot V_y)r_x-(U_x\cdot V_x)r_y ,
\end{aligned}
$$
得到
$$
   |E(j_b j_e W)|
        \le B_1 E(j_b O_{xy}W)+\tfrac{B_2}2 E(j_b(O_{xx}+O_{yy})W).
                                                                    \tag{5}
$$
具体地，$j_e=\sum_j\alpha_j\sin t_+/(1+\alpha_j\cos t_+)$。在镜像差的一项里消去相应一对因子，分子正好是上述两行分别乘 $\alpha_j$、$\alpha_j^2$ 后相加。第二行可把 $r_x,r_y$ 换成模上界一，因为它们是所条件化的长度函数。对每项按 (4) 恢复被删的一对，便有 (5)。可先取有限个因子，后在固定图用乘积及一阶导数的一致收敛。

令 $\mathcal D=\tfrac12\sum_x(\partial_{\theta_x^+}-\partial_{\theta_x^-})$，$D_{xy}=\mathcal D O_{xy}=(s_x^-\cdot s_y^++s_y^-\cdot s_x^+)/2$。特别 $D_{xx}=r_x$。若 $W$ 光滑且 $\mathcal D W=0$，对 (5) 的 $b$ 求和，在右边分部积分得到
$$
     \sum_{b\ \text{穿镜}}|E(j_b j_e W)|
       \le B_1 E(D_{xy}W)+\tfrac{B_2}2 E((r_x+r_y)W) .             \tag{6}
$$
这里 $\mathcal D$ 作用于对数配分权得 $-\sum_b j_b$。取 $W=1$，令盒增大，用 (3) 即得 (2)。

## 红外极限和镜像质量层

说明如何应用现成的[零动量刚度证明](../../../ising-to-o-n/work/infrared/stiffness.md#两端紧性)与[镜像质量层](../../../ising-to-o-n/work/infrared/barrier.md#结论和输入)。以下输入均在自由耗尽后使用。

1. **流的二次式。** $n$ 的协方差是闭的、实对称且为 $\ell^2$ 上的有界乘子。其离对角部分恰是极向量角流 $j$ 的负协方差，具有两类坐标和面对角正性。这满足所引零动量证明直至该文 (1) 的条件。具体地，非重合位置的差分由正转移给出，用 $\ell^2$ 界及正间隙控制得到 $C_l |x|^{-3-l}$；其实标量接触常数由 (3) 取 $b$。随后两端紧性、复旋转和闭性均只用这些二阶性质。于是有 $\widehat K(p)=\rho P_T(p)+o(1)$ 和对应的分离空间渐近。也可直接对 $R^{-3/2}$ 的真实整数流使用[旋转定理](../diagonal/rotation.md#结论)，由本页 (3) 及离面导数表示把面对角反射正性传入。任一极限协方差为 $f(|p|^2)P_T(p)$。用[格点动量的序](stiffness.md#格点动量的序和闭性)，$f_i(q)$ 随横向绝对坐标不减，趋于低频常数 $U$。法向谱式在 $|t|\le\delta |q|$ 时的比例介于 $1-C\delta^2$ 与一之间，由 (2) 谱锥给出。取任意窄的近横向锥可知 $f=U$。因此无论用哪一条证明，$\rho=U$。同一格点矩阵比较给 $w>0$ 当且仅当 $\rho>0$。
2. **磁场。** 若 $m=0$，正间隙预测给 $G(x)\le C/(1+|x|)$。据[闭温区的窄锥夹逼](../../../ising-to-o-n/work/continuity/onset.md#零磁化时的红外分支)，[原归一场的红外二分](../../../ising-to-o-n/work/os/vector/infrared.md#二调和性迫使任一极限高斯)同样成立。此处不需可和高温态的逼近。确切地，轴谱 $F(t)$ 的连续代表和 $4\sin^2(t/2)F(t)$ 的单调性可直接用[同层下降量](residue.md#密度和轴值)的证明，$Z$ 各坐标没有不变原子。普通及面对角的频率单调给 $F(|p|_1)-C\le\widehat G(p)\le F(|p|_\infty)$。跨组配对及 Wick 已由串联传入，故全场的紧性、旋转及点间的调和性、可去极点论证照旧，$R^{-5/2}\sum_x f(x/R)s_x$ 的极限为两分量高斯自由场，允许强度为零。
3. **两个流与磁窗的解耦。** [两流解耦](../../../ising-to-o-n/work/continuity/decouple.md#联合极限与散度)的矩界由本页 (3) 给出。角变分时 $j$ 的导数为光滑有界的 $j'$，其局部平均收敛至 $b$，由跨组配对对三角多项式成立后作一致逼近。于是该页的散度、反射零范数及接触分类证明适用，常数 $\beta G(e_1)$ 换成 $b$。不必先知道磁场的方差归一，直接用第二步的 $R^{-5/2}$ 定标即可。强度为零时下段直接用 $W=1$。

最后按[镜像质量层 (3)–(10)](../../../ising-to-o-n/work/infrared/barrier.md#折叠以及带权变分)取两个实流窗 $B_R,A_R$ 及由两角和 $\cos(\theta_x^++\theta_x^-)$ 制成的 $W_R$，因此 $\mathcal D W_R=0$。这里使用 (6)，把 $B_1 D_{xy}+B_2(r_x+r_y)/2$ 乘所引文的 $R^{-2}a(x_e/R)$ 后相加。三个二次项的连续极限都是同一镜像点积 $D(a)$，因为额外两项各只移动一个端点一格，该文的镜像二次积论证允许这些位移。左边先由精确角变分把镜面层换成光滑窗，再用第一步的二点和第三步的解耦。因此在正强度高斯分支得到
$$
       \rho\,c_{a,\xi}\,E\psi(S(v))
              \le (B_1+B_2) E\big[D(a)\psi(S(v))\big],
                              \qquad c_{a,\xi}>0 .
$$
$S(v)$ 是支在镜像两流之外分离球壳的两侧正规序模长平方和。按[连续高斯质量屏障](../../../ising-to-o-n/work/infrared/barrier.md)，用有界截断逼近 $e^{-t S(v)}$ 后令 $t\to+\infty$，归一后的镜像点积趋于零。于是 $\rho=0$。磁场强度为零时由 $W=1$ 得相同结论。这证明 $m=0$ 蕴含 $\rho=0$。若 $m>0$，直接用[单极长程序的 Ward 下界](stiffness.md#由六片通量读出-m)，所需全部角和流正性均如前，得到 $w>0$，完成 (1)。

## 与普通软标量的界线

以固定 $c$ 和固定图先将软标量势的优选半径 $v$ 送至无穷，[局部消角 (2)](subdivision.md#局部消去紧链角)取全部链，即得当前的冻结整数权。自由盒可在边界固定零通量，内部取全部允许的流，或直接在对偶自由图取上述冻结定义。此页的逆向结论用的是冻结作用的角独立键权。有限半径时[涡线代价](maxwell.md#定理一有涡线代价的-villain-权)耦合多个边的整数 $k$，(4) 的乘积证明不会直接作用于它。这里并未把这一步当成连续极限上的普适性结论。
