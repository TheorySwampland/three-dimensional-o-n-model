# 固定窗内的偶投影方差

用[转动估计](rotation.md)的记号，在边长 $L$ 的三维偶周期立方体上，$3\le N<\infty$，最近邻边强 $\beta$ 在正紧区间，齐次场 $0<h\le1$。以 $z$ 记隐去 $XZ$ 平面后的投影。记
$$
                         c=h\sum_j G_{0j}^2 .
$$
以下为研究证明，待复核。

## 结论

设 $F$ 在 $D\subset\mathbb Z^3$ 上读取 $z$，光滑，全部二阶偏导绝对值至多一，$F(-z)=F(z)$。记 $l$ 为 $D$ 的最大范数直径，$L\ge4l+8$，$F_x$ 为平移。任意实点权 $f$ 有
$$
       \boxed{\qquad
          h\operatorname{Var}_\mu\sum_x f_x F_x
                    \le C e^{C l} c^{1/9}\sum_x f_x^2 .
            \qquad}                                                  \tag{1}
$$
$C$ 只依赖 $N$ 和逆温范围。比[连通块 (9)](component.md#四任意偶投影读数)多了对直径和二阶导数的依赖，改进在于保留了平方和并且对格点权使用二阶范数。

## 一　导数与读数不在同一点

允许 $i,k$ 在同一窗内，令
$$
     H_{ik;j}=\langle X_i Z_k Z_j\rangle,\qquad
     R_{ik;j}=H_{ik;j}^2/M_{ij}.
$$
由[符号与振幅的比较 (4)](rotation.md#一条件圆周的三个读数)及对 $X_i Z_k$ 作共同转动，
$$
    0\le H_{ik;j}\le m_i K_{kj},\qquad
                      h\sum_j H_{ik;j}=M_{ik}.                       \tag{2}
$$
将证明
$$
                h\mathbb E\sum_j R_{ik;j}
                          \le C e^{Cl} c^{1/9} .                     \tag{3}
$$
同点时已知。对于 $i\ne k$，取从 $i$ 到 $k$ 的三条内部顶点互不相交的简单路，每条长至多 $3l+2$。三坐标差都非零时按三种循环次序依次走完各轴。恰两轴有差时取两种次序，再将一路沿第三轴移一层并补两端。只一轴有差时取直线与两条分开平移后补端的路。记
$$
              P=\max_{\gamma}\prod_{u\in\gamma\setminus\{i,k\}}r_u^2 ,
$$
只在这三条路中取最大。则
$$
     \mathbb E\big[r_i^{-2/5}P^{-11/5}\big]\le C e^{Cl}.             \tag{4}
$$
事实上最大至少为几何平均，所以各内部点对 $r_u^2$ 的负幂至多 $11/15<1$。球面先验下 $r_u^2$ 是 $\operatorname{Beta}(1,(N-2)/2)$。给定其它全部自旋时，单点密度相对先验有一致上界，逐点积分即得。

以 $C_l$ 表至多 $C e^{Cl}$ 的常数。条件圆周的局部移荷给
$$
       m_k\ge C_l^{-1} r_k^2 P m_i,\qquad
       M_{ik}\le C_l(r_i^2 P)^{-1} A_i .                              \tag{5}
$$
确实沿路每步普通边 $u,v$ 移动一枚单位电荷，代价至多 $C/(r_u r_v)$。这是[删边估计 (4) 后的导数比较](../../embedding/energy.md#有界电荷的局部换位)，其中边强 $s=\beta r_u r_v$，净流期望只用上界，故导数代价是 $C/s$。先把场接到 $o$。一式比较 $i-o,k-o$，二式比较 $i+k-2o,2i-2o$，最后分别乘回各自实际半径，正得到 (5)。

还要用 $2m_i M_{ij}\ge A_i m_j,\ A_i\ge m_i^4/r_i^2$ 及
$$
                   m_j\ge 2m_k K_{kj}/r_k^2 .                       \tag{6}
$$
前两条同[转动估计第一节](rotation.md#一条件圆周的三个读数)，保留半径。第三条仿同处的末项，以 $k$ 为零角点，比较余弦 $\cos(\theta_o-\theta_k)$ 与 $\cos(\theta_j-\theta_k)$；正弦乘积同样非负。

由 (2)、(5)、(6) 得
$$
 \begin{aligned}
   R_{ik;j}
      &\le\frac{2m_i^2 K_{kj}H_{ik;j}}{A_i m_j}
        \le C_l\frac{m_i}{r_i^2 P^2}\frac{H_{ik;j}}{M_{ik}},\\
   R_{ik;j}
      &\le\frac{2r_i^2 K_{kj}^2}{m_i m_j},\\
   R_{ik;j}
      &\le C_l\frac{r_i^2 K_{kj}}{m_i^2 P}.
 \end{aligned}
$$
仍按五、三、一相乘，得到
$$
   R_{ik;j}^9\le C_l
      \left(r_i^{-2/5}P^{-11/5}\frac{H_{ik;j}}{M_{ik}}\right)^5
      \left(\frac{K_{kj}}{m_j}\right)^3 K_{kj}^4 .
$$
第一项对 $h\mathbb E\sum_j$ 的积分由 (2)、(4) 控制，第二项由平移不变性积分为一，第三项由[条件四次矩](conditional.md)控制。Hölder 给 (3)。

## 二　一般奇函数的原函数

用 $w_i^\alpha=\partial_{z_i^\alpha}\psi$，$z^\alpha$ 为任一可见轴。在投影方差的分部积分中，每个 $F_x$ 和 $i\in x+D$ 都给出形如
$$
               \mu(X_i B(z)w_i^\alpha),\qquad B=\partial_{z_i^\alpha}F_x
$$
的读数。$B$ 在全部可见轴同时反号下为奇。按顺序逐根轴在全图反号，从 $B$ 到 $-B$ 望远镜相减后除以二，得到至多 $N-2$ 项，每项关于其中一根轴 $Y$ 反号为奇，各坐标一阶导数仍以一为界。下文 $B$ 表这样的一项，写 $D'=x+D$。

取 $\delta Y=Z,\ \delta Z=-Y$，转角 $t$ 后的可见投影记为 $z(t)$。取
$$
                     U=\frac12\int_0^\pi B(z(t))\,dt .
$$
由 $B(z(\pi))=-B(z)$，有 $\delta U=-B(z)$。以初始 $Y,Z$ 作变量，每个 $Z_k$ 的偏导至多 $\frac12\int_0^\pi\sin t\,dt=1$，$k\notin D'$ 时导数为零。该偏导沿球内的弦使用，因转动后的投影始终在相应闭球内。共同转动不改作用，故
$$
           \mu(X_i B(z)w_i^\alpha)=
             \sum_j\mathbb E\!\left[
                 \langle X_i U Z_j\rangle\,\partial_{Y_j} w_i^\alpha\right],
       \qquad
           |\langle X_i U Z_j\rangle|\le\sum_{k\in D'} H_{ik;j} .      \tag{7}
$$

为证不等式，给定 $z$ 和隐轴全部绝对值。$U$ 不读 $X$ 的符号，可以先平均它，得到非负的条件 $X_i$ 均值。在 $Z$ 轴的零场 Ising 符号上抽 FK 簇，反转 $j$ 所在簇，$U$ 的改变至多为该簇内 $k\in D'$ 的 $2|Z_k|$ 之和。取反转前后平均，乘 $|Z_j|$ 后按连接概率求和，恢复的正是 (7) 中各个条件三点。

## 三　对窗口求和

现在固定一根 $\alpha$、一个相对槽 $i-x$ 和望远镜中的一项。对 $x,j$ 及投影边缘在 (7) 右侧用 $M_{ij}$ 加权 Cauchy。因 $i$ 与 $x$ 一一对应，二阶导数一侧的平方和至多为 $\|\mathcal L\psi\|_2^2$，见[投影平方 (7)](../../center-kernel/projection.md#三梯度方程给出的平方恒等式)。另一侧按 (3) 至多为
$$
         |D|\sum_x f_x^2\sum_{k\in x+D}\mathbb E\sum_j R_{ik;j}
                 \le C_l |D|^2 c^{1/9} h^{-1}\sum_x f_x^2 .
$$
开方后按槽和分量求和，使用投影算子的像稠密性，将 $|D|\le(1+l)^3$ 吸收到 $C_l$ 就得到 (1)。
