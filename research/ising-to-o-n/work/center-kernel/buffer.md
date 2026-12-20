# 球面乘积核上任意三份边缘不满足统一的代价比较

取 $N\ge2$，$\beta>0$ 固定。在 $n$ 个球面变量上用
$$
 K(x,y)=\exp\{-\tfrac\beta2\sum_{i=1}^n|x_i-y_i|^2\}.
$$
这与真实柱的 $C_B$ 只差常数。[变分原理](action.md)只提出对一条真实路径的三份相邻边缘比较跨两步代价。本页说明若只看核，允许任意三份边缘，则这个比较在数量级上不成立。

## 三个构形

取固定坐标平面内方向角分别为 $-\pi/6,0,\pi/6$ 的单位向量，各自重复 $n$ 次，得 $x_-,x_0,x_+$。置
$$
       \epsilon=e^{-n\beta(1-\cos(\pi/6))},\qquad a=2+\sqrt3 .
$$
在这三个点上 $K$ 的近邻项为 $\epsilon$，两端直接项为 $\epsilon^a$。取
$$
       d=\epsilon^3,\qquad m=\epsilon^{8/3}.
$$
$p$ 在 $x_-,x_+$ 的质量为 $1/2+d,1/2-d$，$r$ 的顺序相反。$q$ 在两个端点的质量均为 $(1-m)/2$，在 $x_0$ 的质量为 $m$。则固定 $\beta$，当 $n\to\infty$，
$$
 \boxed{\qquad
   S(p,r)\ge c\epsilon^3\log(1/\epsilon),\qquad
   S(p,q)=S(q,r)\le C\epsilon^{10/3}.
 \qquad}                                                            \tag{1}
$$

## 证明

记 $\alpha,\zeta,\alpha'$ 为 $p,q,r$ 的[自耦合配平测度](action.md#一配平和单层代价)。例如 $p_i=\alpha_i\sum_j K_{ij}\alpha_j$，故 $0\le \alpha_i\le\sqrt{p_i}$。对任意两份配平测度 $\alpha,\zeta$，令 $\lambda_{ij}=\alpha_i K_{ij}\zeta_j$。跨两边缘的 $S$ 即下式对耦合 $g$ 的最小值，
$$
 1-\sum_{ij}\lambda_{ij}
   +\sum_{ij}\big(g_{ij}\log(g_{ij}/\lambda_{ij})-g_{ij}+\lambda_{ij}\big).
                                                                    \tag{2}
$$
求和只在两份支撑上。各括号非负，首项为 $\tfrac12\|\alpha-\zeta\|_K^2\ge0$。

对 $p,r$ 使用 $\alpha,\alpha'$。从负端到正端必须有 $g_{-,+}\ge2d$，但 $\lambda_{-,+}\le\epsilon^a$。只保留该括号即得下界，因为 $a>3$。

对 $p,q$ 的上界，写 $\zeta_-=\zeta_+=B,\ \zeta_0=C_0$。配平方程为
$$
     (1+\epsilon^a)B^2+\epsilon BC_0=(1-m)/2,\qquad
                C_0^2+2\epsilon B C_0=m .
$$
得 $B$ 有统一正下界，$C_0=O(m/\epsilon)$。于是
$$
       \epsilon B C_0=m/2+O(m^2/\epsilon^2),\qquad
       B^2=1/2-m+O(m^2/\epsilon^2+\epsilon^a).
$$
又 $\alpha_\pm=\sqrt{p_\pm}+O(\epsilon^a)$。从而 (2) 首项为 $O(m^2/\epsilon^2)$。

试验耦合向两端分别留 $(1-m)/2$ 原地不动，余下 $m/2+d,m/2-d$ 分别送到中点。对 (2) 的各括号用 $(g_{ij}-\lambda_{ij})^2/\lambda_{ij}$ 作上界。两个原地项的 $\lambda$ 一致离零，与 $g$ 的差为 $O(m+d+\epsilon^a)$。两个直达对端项 $g=0$，$\lambda\le C\epsilon^a$。送到中点两项的 $\lambda=m/2+O(m^2/\epsilon^2+md)$，故其总代价为
$$
        O\big(d^2/m+m^3/\epsilon^4+md^2\big)=O(\epsilon^{10/3}).
$$
因 $a>10/3$，合并即证 (1)。对称性给另一对同样的结论。

## 正密度与支撑限制

每个固定有限空间上把各原子用光滑近似单位代替，并混入趋零的均匀概率，仍可使 (1) 在改变绝对常数后成立。这里先固定 $n$ 再选逼近精度。说明连续性时，对收敛的边缘列，最优耦合的聚点和相对熵下半连续性给 $\Phi$ 的下极限界。上极限由原最优耦合在两侧分别使用与新边缘之间的近恒等随机化，互信息不增加，连续有界的 $\log K$ 积分收敛。对此处的原子逼近，随机化就是上述平滑与混合。对三个 $\Phi$ 分别使用即得 $S$ 收敛。

因此即使只考虑满支撑、光滑、严格正的密度，对任意边缘也不能用与层大小无关的常数控制 $S(p,r)/(S(p,q)+S(q,r))$。例中没有要求密度的单点条件上下界一致，更没有实现固定层内相互作用和两侧同一端权下的真实三层边缘。
