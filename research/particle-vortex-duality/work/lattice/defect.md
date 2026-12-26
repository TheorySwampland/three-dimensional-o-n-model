# 固定电荷下裸单极的短距障碍

研究推导，待复核。取[软标量 Maxwell 格点模型](maxwell.md)中只将约束改成 $dm=\delta_x-\delta_y$ 的单位单极对。没有在两端另加算符。以下结果约束这种定义的**完整欧氏二点分布**，不排除只比较分离插入、另作端点整饰或取红外极限。

## 命题

按 [GG 参数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperKappa.lean#L39-L55)，固定 $e,\kappa>0$，
$$
    g^2=e^2\epsilon,\qquad \lambda_f=\kappa g^2,\qquad
    r_f^2=\epsilon/e^2,\qquad |\delta m|\le Cg^2 .
$$
固定 $\ell,\delta_0$ 后，GG 的 $C'5^{-N}$ 反项界足够。每个 $\epsilon$ 先让环面边长趋无穷。沿任意给定热力学子列可再抽子列，使可数个比值
$$
       M_\epsilon(z)=\lim \frac{Z_{\delta_0^{\rm pt}-\delta_z^{\rm pt}}(0)}{Z_0(0)}
$$
同时存在，$\delta_x^{\rm pt}$ 只表示点荷。它们在 $[0,1]$ 中，见[自旋表示 (2)](maxwell.md)。无需先有带单极的连续极限。

任取乘法定标 $b_\epsilon\ge0$。令
$$
 S_\epsilon= b_\epsilon\epsilon^6\sum_{x,y\in\mathbb Z^3}
       M_\epsilon(y-x)\,\delta_{(\epsilon x,\epsilon y)}+B_\epsilon .
                                                                    \tag{1}
$$
对偶格原点选在一个立方体中心。$B_\epsilon$ 可为任意分布，支于
$$
        |u-v|\le r_\epsilon,\qquad
        r_\epsilon=o\left(\sqrt{\epsilon/\log(1/\epsilon)}\right).
$$
**若 (1) 在 $\mathcal D'(\mathbb R^3\times\mathbb R^3)$ 中收敛，则极限支于对角。** 特别地，单靠两端乘法定标和任意对角接触项，无法得到分离窗协方差非零的磁场二点分布。这里比值用两点总配分除真空配分，$b_\epsilon$ 可包含任意指数自能补偿。

## 估计一　半径二阶矩

在有限环面的真空期望下，
$$
                  \limsup_{n\to\infty} E r_x^2\le C_1               \tag{2}
$$
对充分小 $\epsilon$ 一致，$n$ 为环面边长。给每个原格点补一个 Haar 相位 $\eta$，将边角平移 $D_{\rm pr}\eta$ 再化为主值。折回时对 $m$ 加相应的整数上边界，保持 $F$ 不变，因此所有半径矩不变。此时固定连接和整数面场，物质部分是复场 $\phi=r e^{i\eta}$ 的通常 Lebesgue 积分，动能
$$
       \frac12\sum_{l=xy}|e^{ib_l}\phi_y-\phi_x|^2
           =\tfrac12\langle\phi,L_b\phi\rangle .
$$
在这个条件下取参考复高斯，动能中换 $L_b$ 为 $L_b+g^2 I$。各点二阶矩不超过 $2(L_0+g^2 I)^{-1}_{xx}$。事实上按邻接矩阵的幂展开逆算子，取绝对值只需删去每步相位。固定 $g$ 时后者在大环面有统一常数，因为极限为
$$
      2\int_{[-\pi,\pi]^3}\frac{d^3p}{(2\pi)^3(\lambda(p)+g^2)},
      \qquad \lambda(p)=4\sum_i\sin^2(p_i/2),
$$
可再用 $1/\lambda(p)$ 支配。四阶矩因而也有统一常数。这里只在每个固定 $g$ 让 $n$ 充分大。

略去常数后，实际条件密度相对参考高斯正比于
$$
      \exp\{g^2\sum_x(-\kappa|\phi_x|^4+A|\phi_x|^2)\},
      \qquad A=2\kappa r_f^2-\delta m/(2g^2)+1/2 ,
$$
$|A|$ 一致有界。分母以 Jensen 下估为 $\exp(-C g^2 n^3)$。分子再乘 $\exp(g^2\sum_x |\phi_x|^2)$ 后，逐点四次多项式有统一上界，故整个期望至多 $\exp(C g^2 n^3)$。再用 Jensen 得实际条件下 $E\sum_x |\phi_x|^2\le C n^3$。积分连接后用真空平移不变性即得 (2)。这一估计不要求给定连接时的平移不变性。

## 估计二　移整数串与连续角

以
$$
    G(z)=\int_{[-\pi,\pi]^3}\frac{e^{ip\cdot z}}{\lambda(p)}
                     \frac{d^3p}{(2\pi)^3},\qquad c=g^2/(4\pi^2)
$$
记无限格 Green 函数和刚度。对任意 $z$ 以及坐标方向 $i$、整数 $d\ge1$，有
$$
\begin{aligned}
 \log M_\epsilon(z)&\le -(G(0)-G(z))/c,\\
 \log M_\epsilon(d e_i)&\ge -(G(0)-G(d e_i))/c-C_2 d\log(2d).
\end{aligned}                                                       \tag{3}
$$
第一行由 [Coulomb 分解 (5)](maxwell.md) 在 $s=t=0$ 得到。有限环面的零均值逆 $G_n$ 在固定格点处趋于 $G$，由 Fourier 和在原点附近以 $C|p|^{-2}$ 按壳求和即可。

为证第二行，在对偶格取从 $0$ 到 $d e_i$ 的单位直串 $a$，$\partial a=q$。实原格边表 $u$ 暂任取。把真空样本中的 $b$ 换成 $b+u$，对偶整数表 $*m$ 加 $a$。若角移出主值域，则折回并相应加整数旋度。此变换对两种约束下的底测度是保测双射，$X$ 增加 $a+Ru/(2\pi)$。真空在 $(b,m)\mapsto(-b,-m)$ 下不变，故用 Jensen 得
$$
 \log \frac{Z_q(0)}{Z_0(0)}
 \ge -\frac{\|a+Ru/(2\pi)\|^2}{2c}
      - \sum_{l=xy} E[r_xr_y\cos b_l](1-\cos u_l)
 \ge -\frac{\|a+Ru/(2\pi)\|^2}{2c}-C\|u\|^2 .                     \tag{4}
$$
最后一步用了 (2)。选择 $u=-2\pi R^\mathsf T G_n a$，$G_n$ 逐分量作用。恒等式 $RR^\mathsf T+DD^\mathsf T=L$ 在对偶边上按分量理解，$L$ 是标量格拉普拉斯。把 Fourier 相位取在元胞中心，则 $D$ 的符号为 $i p'$，$R$ 为 $i p'\times$，$p'_j=2\sin(p_j/2)$，故恒等式成立。于是
$$
 \|a+Ru/(2\pi)\|^2=\langle q,G_n q\rangle+d^2/n^3,\qquad
 \|u\|^2\le4\pi^2\langle a,G_n a\rangle .
$$
这里 $d^2/n^3$ 来自不可用周期旋度消去的常向量。固定格距及 $d$ 后送 $n\to\infty$，最后一项中的内积趋于 $\sum_{s,t=1}^d G((s-t)e_i)\le C d\log(2d)$。代入 (4) 得 (3)。

所用的 Green 函数界是
$$
      |G(z)|\le C/(1+|z|),\qquad G(d e_i)\ge c_*/d \quad(d\ge1).
$$
取最大坐标的绝对值 $j$，先对这根轴的 Fourier 变量积分，得到其余两变量上的核 $e^{-j\rho}/(2\sinh\rho)$，$\cosh\rho=1+\lambda_\perp/2$，由等比级数可验。$\rho$ 与横动量的模可比，取绝对值得上界。轴上无其余相位，保留横动量模 $\le 1/d$ 得下界。

## 从两个尺度排除分布极限

若极限在对角外非零，取一个支于离对角正距离的固定测试见证。由 (3) 第一行，$G(y-x)=O(\epsilon)$ 在该测试的格点对上一致成立。因而
$$
                b_\epsilon e^{-G(0)/c}\ge c_0>0                    \tag{5}
$$
对充分小格距成立。取小的固定 $A_0>0$，
$$
   d_\epsilon=\left\lfloor\frac{A_0}{\sqrt{\epsilon\log(1/\epsilon)}}\right\rfloor,
     \qquad t_\epsilon=\epsilon d_\epsilon .
$$
在 (3) 第二行，$G(d_\epsilon e_i)/c\ge c'/t_\epsilon$，误差乘 $t_\epsilon$ 后至多 $C A_0^2$。取 $A_0$ 足够小，由 (5) 得
$$
         b_\epsilon M_\epsilon(d_\epsilon e_i)
                    \ge c_0\exp(c''/t_\epsilon).
$$

取非负光滑紧支 $f$ 在一个小球等于一，$w$ 非负光滑、支在 $1/2<|z|<2$ 且 $w(e_i)=1$。令
$$
     K_\epsilon(u,v)=e^{-1/\sqrt{t_\epsilon}} f(u)
                        w((v-u)/t_\epsilon).
$$
这些核支在同一紧集并按全部导数趋零。$B_\epsilon$ 与之配对为零。其余各项非负，只留 $y-x=d_\epsilon e_i$，则
$$
       S_\epsilon(K_\epsilon)\ge c_3\epsilon^3
               \exp(c''/t_\epsilon-1/\sqrt{t_\epsilon})\to\infty .
$$
若分布收敛，它们在固定紧集的测试 Fréchet 空间上一致有界，作用于此趋零列必须趋零，矛盾。

这个矛盾使用裸单极的完整二点，包括趋近对角但格点间距发散的测试。它没有使用非高斯性，也没有从 GG 的真空质量隙推断带荷扇区的质量。若匹配目标只取大尺度低能部分，或重定义插入而改变 (3)，还须重新判断。
