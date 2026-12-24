# 任意临界边界下有限窗 Gram 阵的总变差极限

研究推导，待复核。沿用[局部能量](interior.md)的 $|\beta-NG_0|\le C_0$，$G=U/G_0$，$r=\lfloor\min(R/4,cN^{1/3})\rfloor$。取固定有限点集 $F\subset Q_{R/2}$ 和其中无重复的无向非自环边表 $\mathcal A$，不必最近邻。写 $C_{ij}=s_i\cdot s_j$，
$$
 X=\big(\sqrt N(C_{ij}-G(i-j))\big)_{ij\in\mathcal A}.
$$
令 $P$ 为 $\ell^2(\mathbb Z^3)$ 上 Fourier 乘子 $(\widehat G*\widehat G)^{-1}$，在零点补零，星号为动量卷积（概率 Haar 测度）。写 $q_{uv}(i)=G(i-u)G(i-v)$。定义
$$
      S_{ij,uv}=G(i-u)G(j-v)+G(i-v)G(j-u)
                                   -2\langle q_{ij},P q_{uv}\rangle.
$$
以 $S_{\mathcal A}$ 表示相应的有限子阵。

## 结论

对 $Q_R$ 外任意确定边界，
$$
 \boxed{\qquad
 d_{\rm TV}\big(\operatorname{Law}(X),\mathcal N(0,S_{\mathcal A})\big)
       \le C_F\left(\sqrt N/r^2 + N^{-1/4}\log(2N)\right).
 \qquad}                                                             \tag{1}
$$
例如 $R\ge N^{1/3}$ 时右端可取 $C_F N^{-1/6}$。同一速率适用于任意无限体积 Gibbs 态。故任意两态在 $F$ 上对所有共同正交旋转不变、绝对值至多一的可测测试之差为 $O_F(N^{-1/6})$，测试可随维数改变。等价地，在每份态上先独立作一次共同 Haar 旋转，所得两份有限窗自旋律在总变差下相距 $O_F(N^{-1/6})$。这加强了[欧氏距离结果](boundary.md)，但此处的总变差只比较去掉整体取向以后的律。

## 无限格点的协方差

$P$ 有界，$q_{uv}\in\ell^2$ 且范数一致有界，由 $G(x)\le C/(1+|x|)$ 即得。$S$ 是协方差为 $G_{iu}G_{jv}+G_{iv}G_{ju}$ 的对称高斯阵投影掉所有对角坐标后的协方差。事实上有限对角组合的方差是系数的 Fourier 变换在权 $2(\widehat G*\widehat G)$ 下的平方范数，三角多项式在此有限测度下稠密。与 $ij$ 的交叉核为 $2q_{ij}$，故投影系数正是 $P q_{ij}$，按此加权范数理解。由 $\widehat G\ge1/(12G_0)$，未投影时任意有限实对称系数阵 $H$ 的方差 $2\operatorname{tr}(H G H G)$ 至少为 $2(12G_0)^{-2}\|H\|_{\rm HS}^2$。给非对角组合加对角组合再取下确界，得 $S_{\mathcal A}$ 严格正定。$S_{ii,uv}=0$，且
$$
 G_0\mathcal L_i S_{ij,uv}
   =\mathbf1_{i=u}G(j-v)+\mathbf1_{i=v}G(j-u)
                         -2G(i-j)(P q_{uv})(i).                    \tag{2}
$$
最后一项对 $q_{ij}$ 的第一指标取 Laplace 算子得到。

## 条件律的 Stein 等式

可设 $r\ge N^{1/4}$，否则 (1) 平凡。对以 $F$ 中一点为心、半径 $r$ 的小盒条件于其外，平移盒心到原点。用此条件律的点积均值 $g$ 作中心，记
$$
 Y_{ij}=\sqrt N(C_{ij}-g_{ij}),\qquad Y=(Y_{ij})_{ij\in\mathcal A}.
$$
取 $f=f(Y)$，先设 $f$ 光滑且自身和一阶偏导的上界为一。定义
$$
      R_{ij}=\langle Y_{ij} f\rangle,\qquad
      L_i=b\sum_{l\sim i}R_{il},\qquad
      f_{uv}=\langle\partial_{uv} f\rangle .
$$
$R$ 对称、对角全零，由[小盒方差](boundary.md#小盒中的方差)一致有界。在 $Q_{r/4}$ 先保留 $g$，得到
$$
 G_0\mathcal L_i R_{ij}
  =-L_i g_{ij}+
     \sum_{v:\ iv\in\mathcal A} f_{iv}
                      (g_{jv}-g_{ij}g_{iv})+O_F(N^{-1/2}+r^{-2}).  \tag{3}
$$
在[球面分部](boundary.md#平均方程)中乘 $f$，减去原等式乘 $\langle f\rangle$，再乘 $\sqrt N$。触及 $i$ 的导数项是
$\langle(C_{jv}-C_{ij} C_{iv})\partial_{iv} f\rangle$，由方差界与有界性可改用均值，误差 $O_F(N^{-1/2})$。$e_i C_{ij}$ 分离均值后除线性项外仅余
$\sqrt N\operatorname{Cov}((e_i-\langle e_i\rangle)(C_{ij}-g_{ij}),f)$，同样为 $O(N^{-1/2})$。对角乘子 $D_i R_{ij}$ 是 $O(r^{-2})$，由[局部能量的对角估计](interior.md#提取对角)。这给出 (3)，包括 $i=j$。

将 (3) 减去 (2) 乘 $f_{uv}$ 并对 $\mathcal A$ 求和。得到 $w_{ij}=R_{ij}-\sum_{uv} S_{ij,uv} f_{uv}$ 满足
$$
 G_0\mathcal L_i w_{ij}=-D'_iG(i-j)+E'_{ij},
 \qquad D'_i=L_i+\sum_{v:\ iv\in\mathcal A}f_{iv}G(i-v)
                       -2\sum_{uv\in\mathcal A} f_{uv}(P q_{uv})(i).
$$
为了让 $|L_i|/r$ 不造成体积损失，写
$$
 D'_i-L_i=B_i,\qquad
 \|B\|_{\ell^2}\le C_F,\qquad
 |E'_{ij}|\le C_F\{N^{-1/2}+r^{-2}
              +r^{-1}(\mathbf1_{i\in F}+|B_i|+|D'_i|)\}.
$$
这里 $g-G$ 只用 $O(1/r)$。记 $m=\lfloor c_1 N^{1/4}\rfloor$，$c_1$ 足够小。在 $Q_{2m}$ 内移中心用[紧支撑测试](../../../ising-to-o-n/work/phase-diagram/diagonal.md#一结论)，半径 $l$ 取不超过 $m$ 的整数。测试的行绝对和至多 $C(1+|i-z|)^{-2}$，平方可和。故
$$
      |D'_z|\le C_F(1/l+l N^{-1/2}+1/r)
                        + (C_F l/r)\sup_{i\in Q_l(z)} |D'_i| .
$$
取 $l$ 为到 $Q_{2m}$ 之外距离的一小固定倍，按[局部能量](interior.md#提取对角)的加权最大点做法（这里权为距离的一次方），得 $\sup_{Q_m}|D'_i|\le C_F N^{-1/4}$。

在[混合差分估计 (3)](interior.md#局部方程的反演)中，$e$ 的常数部分为 $O_F(N^{-1/2})$。对余下的 $r^{-1}(\mathbf1_{i\in F}+|B_i|)$，在半径 $l$ 的六维球求和至多为 $C_F l^{9/2}/r$，由 Cauchy 即得。因只看固定端距，这在该证明的混合差分费用中总计 $O_F(1/r)$。于是恢复 $f$ 的范数，得到
$$
 \left|\langle Y_{ij} f(Y)\rangle
        -\sum_{uv\in\mathcal A} S_{ij,uv}
                              \langle\partial_{uv}f(Y)\rangle\right|
      \le C_F N^{-1/4}(\|f\|_\infty+\|\nabla f\|_\infty)
                    \qquad(ij\in\mathcal A).                        \tag{4}
$$

## 从光滑测试到总变差

写 $\Sigma=S_{\mathcal A}$，$Z\sim\mathcal N(0,\Sigma)$。对 $|H|\le1$，先以尺度 $\epsilon$ 的标准高斯卷积得 $H_\epsilon$，$0<\epsilon<1/2$。令
$$
  u(y)=-\int_0^\infty\left[
    \mathbb E H_\epsilon(e^{-t}y+\sqrt{1-e^{-2t}}Z)
                 -\mathbb E H_\epsilon(Z)\right]\,dt .
$$
则 $\operatorname{tr}(\Sigma\nabla^2 u)-y\cdot\nabla u=H_\epsilon-\mathbb E H_\epsilon(Z)$。由高斯密度的一、二阶导数的积分，$\|\nabla u\|_\infty\le C_F$，$\|\nabla^2 u\|_\infty\le C_F\log(2/\epsilon)$。确实短时积分的两上界分别是 $C_F(t+\epsilon^2)^{-1/2}$ 和 $C_F(t+\epsilon^2)^{-1}$，长时有指数衰减。对每个坐标取 $f=\partial_{ij}u$ 用 (4)，得光滑测试误差 $C_F N^{-1/4}\log(2/\epsilon)$。特别，所有允许的条件律沿 $N\to\infty$ 均弱收敛到该非退化高斯，先对一致连续测试固定 $\epsilon$ 后令其趋零即可。

由[Gram 密度 (3)](boundary.md#小盒中的方差)的对数凹性与 Prékopa 定理，$Y$ 有对数凹密度。说明这些密度 $p$ 的一致平移界。取一个内部包含半径二球的固定单纯形。每个顶点的小邻球在高斯律下有正质量，故对充分大 $N$ 及所有边界，每个这样的邻球都有密度不低于某个 $c>0$ 的一点。由对数凹性，单位球内 $p\ge c$。将该球与任意一点作中点并积分，可知 $\sup p\le C$。若远点有 $p\ge c/2$，其与单位球的凸包上同样 $p\ge c/2$，积分迫使其距离有界。沿射线用对数凹性即得 $p(y)\le C e^{-c'|y|}$。沿任意直线密度单峰，故沿线的总变差至多为线上最大值的两倍，将余下坐标积分得
$$
                       \|p(\cdot+h)-p\|_1\le C_F |h|.
$$
高斯律也满足该式。于是去掉平滑只需 $C_F\epsilon$，取 $\epsilon=N^{-1/4}$ 得到 $Y$ 的总变差界。

最后由[局部能量 (1)](interior.md#临界窗口内的局部能量偏差)，$X-Y$ 是条件律中长度至多 $C_F\sqrt N/r^2$ 的常向量。用高斯平移界，平均小盒外部即证 (1)。共同旋转以后给定 Gram 阵的条件核是同一个紧群轨道上的均匀律，故最后的推论也成立。
