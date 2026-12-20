# 保住一条远腿的削弱在尾部无损

取三维最近邻铁磁 XY 的自由态，固定 $\beta_\chi\le\beta\le\beta_m$。记 $G(y)=c(\delta_0-\delta_y)$。给定确定的半径 $0<p_x\le1$，把耦合改为 $\beta p_xp_y$。写 $p|_D$ 表示只在 $D$ 应用这次削弱，其余取一。沿用[逐链剩余图](../../xy-threshold/remaining.md#在固定根留下的长腿)的极限次序，写
$$
 \lambda_i(r)=\lim_{|b|\to\infty}\frac{G^r(i,b)}{G(b)}
               \quad(r\text{ 只改有限处}),\qquad
 \Lambda_i(p)=\inf_{D\text{ 有限}}\lambda_i(p|_D).
$$
由[固定削弱](../../xy-threshold/arm.md#固定削弱下的长腿)与 Ginibre，有限处的值严格正，$\Lambda_i(p)$ 也等于沿任一增大穷竭的极限。

## 结论

有如下等价性。
$$
 \boxed{\quad
   \Lambda_i(p)>0\text{ 对某个 }i
    \quad\Longleftrightarrow\quad
   \lim_{R\to\infty}\Lambda_j(p|_{Q_R^c})=1\text{ 对每个 }j .
 \quad}                                                               \tag{1}
$$
若左侧成立，则全部 $\Lambda_j(p)>0$。这里 $Q_R$ 是原点为心的立方盒。右侧等价地说，只要把已给定的削弱截去足够大的固定内窗，外面**任意有限部分**对每个固定源的远腿损失便一致小。

因而当[正融合](../../xy-threshold/fusion.md) $\kappa>0$ 时，普通极限单臂的全部剩余半径 $p_x=\sqrt{1-T_x}$ 几乎必然满足 (1)，其中 $T_x$ 为在 $x$ 的实际总停留时间。事实上此时左侧已由[普通链的移根](../../xy-threshold/remaining.md#在固定根留下的长腿)证明。

## 远去的改动与固定窗的独立性

取任意一列有限处改动的 $r_n\in(0,1]^{\mathbb Z^3}$，在 $Q_n$ 内恒为一。假设
$$
                           \inf_n\lambda_i(r_n)>0 .
$$
对任意固定的有限处削弱 $s$，有
$$
               \lambda_i(s r_n)
                  =\lambda_i(s)\lambda_i(r_n)+o(1).                    \tag{2}
$$
乘法逐点进行。证明时，在每一张改图上取从 $i$ 到 $b$ 的归一有向流，先送 $b$ 远去，记局部极限为 $\mathcal Q_i^{r_n}$。它就是[单源](source-tail.md) $\mathcal Q_i$ 按有限边乘数幂重新加权，因而存在。无源律类似记为 $\mathcal R^{r_n}$。

对每个固定有限箭头表 $k$，令 $D_k$ 表示[缩放降阶乘](alpha-prefix.md#有向流的记号)。改动远离这些边后，删去指定箭头，所余都是改图上的荷矩。固定 $n$ 时先取远腿极限，再由 Ginibre 与未改图比较，得
$$
 \mathcal Q_i^{r_n}(D_k)
 \ \le\ \frac{\mathcal Q_i(D_k)}{\lambda_i(r_n)} .
$$
尤其所有固定边集上的重数一致紧。要支配整份局部极限，还须对**精确模式**比较。固定无向边集 $L$，读其双向重数为 $a$。删去 $L$ 后的归一矩用 $c^{r_n,\setminus L}$ 表示；$B_L(r_n)$ 为删后与删前真空配分之比。只要 $r_n$ 在 $L$ 上未变，
$$
 \mathcal Q_i^{r_n}(a)=
 \prod_{e\text{ 在 }L\text{ 上有向}}\frac{(\beta/2)^{a_e}}{a_e!}
 \frac{B_L(r_n)}{\lambda_i(r_n)}
       \lim_{|b|\to\infty}\frac{
          c^{r_n,\setminus L}(\delta_i-\partial a-\delta_b)}{G(b)} .
$$
最后极限由[单端固定改动](../../xy-threshold/separation.md)的局部 Fourier 展开存在，且不超过未作 $r_n$ 改动而仍删除 $L$ 的值。$B_L(r_n)\to B_L(\mathbf1)>0$，因为任意固定中性整数荷矩由未改图和只留 $Q_n$ 的图夹住，而真空配分比是固定连续局部测试的期望。同样 $\mathcal R^{r_n}$ 局部趋于原无源律。

故 $\mathcal Q_i^{r_n}$ 的任一整图局部极限满足
$$
             \mathcal L\ \le\ (\inf_n\lambda_i(r_n))^{-1}\mathcal Q_i
$$
先对柱集、再对全部事件成立。每个固定窗的散度约束及内部阶乘权最终未变，该窗的条件核只读相邻半边重数。故 $\mathcal L$ 保有 $\mathcal Q_i$ 的全部局部条件核，其密度在每个固定窗外可读。由[一荷尾平凡](source-tail.md#结论)，密度为常数，$\mathcal L=\mathcal Q_i$。于是有全序列局部收敛。

令 $W_s=\prod_{x\to y}(s_xs_y)^{n_{x\to y}}$。这是只读有限组边且值在 $[0,1]$ 内的局部函数。相邻改图的精确关系给
$$
     \frac{\lambda_i(s r_n)}{\lambda_i(r_n)}
        =\frac{\mathcal Q_i^{r_n}(W_s)}
                     {\mathcal R^{r_n}(W_s)}
         \longrightarrow
          \frac{\mathcal Q_i(W_s)}{\mathcal R(W_s)}
        =\lambda_i(s).
$$
这就证明 (2)。

## 耗尽次序

所有固定根的正性等价，由改图上的 $G^r(j,b)\ge G^r(j,i)G^r(i,b)$ 及一条固定格路的严格正下界即可。先设 $\Lambda_i(p)>0$。取远去的有限改动 $r_n=p|_{D_n}$，$D_n\subset Q_n^c$，使
$$
            \lambda_i(r_n)\le\Lambda_i(p|_{Q_n^c})+1/n .
$$
单调性给 $\lambda_i(r_n)\ge\Lambda_i(p)$。对固定 $s=p|_{Q_k}$，在 $n>k$ 时还给出 $\lambda_i(s r_n)\ge\Lambda_i(p)$。代入 (2)，有
$$
           \liminf_n\Lambda_i(p|_{Q_n^c})
                           \ge\Lambda_i(p)/\lambda_i(p|_{Q_k}).
$$
令 $k\to\infty$ 即得一。对每个 $j$ 重复即可。

反过来，若外部某次截断保留正值，则放回固定内窗的正半径削弱，至多再损失一个固定因子。具体地写 $s=p|_{Q_k}$，对任何外部有限改动 $r$，给定固定腿数和有界耦合时[入射重数均值](../../switch/visit/mark.md#余荷固定时的边占用矩)一致有界。故 Jensen 给 $\mathcal Q_i^r(W_s)\ge c_s>0$，而 $\mathcal R^r(W_s)\le1$。用配分比等式并耗尽外部，得 $\Lambda_i(p)\ge c_s\Lambda_i(p|_{Q_k^c})$。这证明 (1)。

## 两荷版本

在[二荷极限](rank-two.md)的假设 $\kappa>0,\ k_\alpha=0,\ k_\delta=1$ 下，用
$$
 \lambda_i^{(2)}(r)
   =\lim_{|u|\to\infty}\lim_{|v|\to\infty}
      \frac{c^r(2\delta_i-\delta_u-\delta_v)}
           {c(2\delta_i-\delta_u-\delta_v)}
   =\frac{\mathcal Q_i^{(2)}(W_r)}{\mathcal R(W_r)}
$$
及相应下确界 $\Lambda_i^{(2)}$，则 (1)、(2) 同样成立。证明把精确模式中的 $i-b$ 改为 $2\delta_i-\delta_u-\delta_v$，归一分母改为未削弱图的同一两荷矩。模式内即使删掉固定 $L$，公式也由原两荷流乘 $W_r$ 和禁止 $L$ 上全部副本后直接取极限。重数紧性用同一个固定荷数上界。随后适用[二荷尾平凡](rank-two.md#迭代极限与尾代数)。不同根的正性传递可用改图中的带荷三角不等式两次移动一枚单位荷，也可用沿固定路径加同向的两列箭头、以局部重数界控制分母。

此论证还没有从一荷正性推出二荷正性。两荷版本的前提是该削弱本身保住了两荷。
