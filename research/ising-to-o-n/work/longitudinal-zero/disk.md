# 圆盘多项式的乘积系数

本页证明[四点图](four.md)所需的圆盘 Jacobi 多项式结论，特别处理非整数参数。取 $\alpha>0$，$a,c$ 为非负整数。引入实系数多项式
$$
 R_{a,c}^{\alpha}(z)
   =\sum_{k=0}^{\min(a,c)}
       (-1)^k\binom ak\binom ck\frac{k!}{(\alpha)_k}
       z^{a-k}\bar z^{c-k}(1-|z|^2)^k,                               \tag{1}
$$
其中 $z,\bar z$ 作形式求导时视作两个变量，$(\alpha)_k$ 为上升阶乘，$R_{a,c}^{\alpha}(1)=1$。记
$$
 \lambda_j^{r,s}(t)=(1-t)^j
       \sum_{k=0}^{\min(r,s)-j}
         \binom{r-j}k\binom{s-j}k\frac{k!}{(\alpha)_k}t^k ,
                 \qquad 0\le j\le\min(r,s).
$$
参数 $\alpha$ 在 $\lambda$ 中省略。

**命题。** 若 $\alpha\ge1$、$r=a+b,\ s=c+d$，则
$$
 \begin{aligned}
 R_{a,c}^{\alpha} R_{b,d}^{\alpha}
    &=\sum_{j=0}^{\min(r,s)} q_j R_{r-j,s-j}^{\alpha},\\
 \lambda_0^{a,c}\lambda_0^{b,d}
    &=\sum_{j=0}^{\min(r,s)}q_j\lambda_j^{r,s},
             \qquad q_j\ge0,\quad \sum_j q_j=1.                      \tag{2}
 \end{aligned}
$$
第一行的展开唯一，因为右边各项的最高双次数依次为 $(r-j,s-j)$，最高系数均正，所有单项式中两个幂的差都相同。对 $0<|z|\le1$ 取 $t=1-|z|^{-2}$，则
$$
      R_{r-j,s-j}^\alpha(z)= z^r\bar z^s\lambda_j^{r,s}(t).
$$
第一行成立就得到第二行在负实轴上的等式，故为多项式恒等式。系数和由 $z=1$ 得到。

## 分解一次内积

在单位圆盘上用概率
$$
        d\nu_\alpha(z)=\frac{\alpha}{\pi}(1-|z|^2)^{\alpha-1}d^2 z .
$$
$z^i\bar z^j$ 的积分为 $\mathbf1_{i=j}i!/(\alpha+1)_i$。$R_{a,c}^\alpha$ 在此概率下两两正交。先取正整数 $\alpha$，把 $z$ 视为 $\mathbb C^{\alpha+1}$ 单位球面方向的首坐标。写球面变量为 $(z,Z)$，将 (1) 中的 $1-|z|^2$ 换成 $|Z|^2$，所得双齐次式关于 $\Delta_{\mathbb C}=\sum_h\partial_h\partial_{\bar h}$ 调和。确实 $\Delta_Z|Z|^{2k}=k(k+\alpha-1)|Z|^{2k-2}$，各项按系数递推抵消。不同总次数的球谐正交，同总次数而双次数不同则用共同相位转动。首坐标律由独立复高斯归一化得到。对一般 $\alpha>0$，固定次数各内积均是 $\alpha$ 的有理函数，由正整数的结论延伸即可。

取 $\alpha>1$、$z,w$ 在闭圆盘内，记 $\rho_z=\sqrt{1-|z|^2}$。有分解
$$
 \begin{aligned}
 R_{a,c}^{\alpha}(z\bar w+\rho_z\rho_w \xi)
  &=\sum_{0\le i\le a,\ 0\le j\le c}
        b_{ij}\,f_{ij}(z)\overline{f_{ij}(w)} R_{i,j}^{\alpha-1}(\xi),\\
 f_{ij}(z)&=\rho_z^{i+j} R_{a-i,c-j}^{\alpha+i+j}(z),
           \qquad b_{ij}>0,\quad b_{00}=1 .                          \tag{3}
 \end{aligned}
$$
这里 $b_{ij}$ 和 $f_{ij}$ 还依赖 $a,c,\alpha$。

先取整数 $\alpha\ge2$。以 $z,w$ 为两单位向量的首坐标，$\xi$ 为其余两个单位方向的 Hermitian 内积，约定对第一向量线性。固定其余第二方向 $W$。第一向量暂不归一，写为 $(z,Z)$。将 (1) 依总次数齐次化，即把 $1$ 换成 $|z|^2+|Z|^2$，其余代入两向量的内积。这是在第一向量上作过酉旋转的上述调和多项式。

在 $Z$ 中，将它按 $\langle Z,W\rangle$、$\overline{\langle Z,W\rangle}$ 和 $|Z|^2$ 展开。每个双齐次部分可以唯一写成 $|Z|^{2k}$ 乘以
$$
        H_{ij}(Z)=|Z|^{i+j}R_{i,j}^{\alpha-1}(\langle Z,W\rangle/|Z|)
$$
的线性组合，因 (1) 的最高系数非零，按 $|Z|^2$ 的幂依次消元即可。$H_{ij}$ 是调和多项式。每个 $i,j$ 出现的整组项必为
$$
     H_{ij}(Z)\sum_{k=0}^{\min(a-i,c-j)}
        d_k\,z^{a-i-k}\bar z^{c-j-k}|Z|^{2k}.
$$
用 $\Delta_Z(|Z|^{2k}H_{ij})=k(k+\alpha+i+j-1)|Z|^{2k-2}H_{ij}$，总调和性及展开唯一性给出
$$
         (k+1)(k+\alpha+i+j)d_{k+1}
                  =-(a-i-k)(c-j-k)d_k .
$$
故令 $|Z|=\rho_z$ 后，第 $i,j$ 项的系数中关于 $z$ 的依赖正是 $f_{ij}(z)$。交换两向量再取共轭，得到关于 $w$ 的依赖为 $\overline{f_{ij}(w)}$，证明了 (3) 的分离形式。

记 $L_{ij}^\beta$ 为 $R_{i,j}^\beta(\xi)$ 中 $\xi^i\bar\xi^j$ 的系数，由 (1) 严格正。比较 (3) 中该单项式的系数，除去 $(\rho_z\rho_w)^{i+j}$ 再令 $z,w$ 从实区间内趋于一。更高次数项均消失，得到
$$
                  b_{ij}
       =\frac{\partial_z^i\partial_{\bar z}^j R_{a,c}^\alpha(1)}
                    {i!j!\,L_{ij}^{\alpha-1}} .                      \tag{4}
$$
分子严格正，因为在 (1) 中代入 $z=1+u,\ \bar z=1+v$，把 $(-1)^k(1-z\bar z)^k$ 合成 $(u+v+uv)^k$，全部系数非负且 $k=0$ 项已给严格正值。固定 $a,c$ 后 (3)、(4) 两侧对参数均为有理函数，分母在 $\alpha>1$ 无零点。故分解及系数正性保持到一切实 $\alpha>1$。

## 取平均得到正定核

令 $L=z\bar w+\rho_z\rho_w\xi$，按 $\nu_{\alpha-1}$ 积分 $\xi$。由 (3) 的常数项，
$$
   \int R_{a,c}^\alpha(L)\,d\nu_{\alpha-1}(\xi)
                   =R_{a,c}^\alpha(z)\overline{R_{a,c}^\alpha(w)}.
$$
另一方面，核
$$
                 \int R_{a,c}^\alpha(L)R_{b,d}^\alpha(L)
                              \,d\nu_{\alpha-1}(\xi)                 \tag{5}
$$
在 $z,w$ 上半正定。确实，将两个因子分别用 (3) 展开。正交性及 $\overline{R_{i,j}}=R_{j,i}$ 使积分只留下指标 $(i,j)$ 和 $(j,i)$ 的配对，各配对给出正常数乘 $f(z)\overline{f(w)}$，其中 $f$ 为对应的两函数之积。

改为先在 $L$ 处作 (2) 第一行的代数展开，再对各项取均值，(5) 等于
$$
             \sum_j q_j R_{r-j,s-j}^\alpha(z)
                              \overline{R_{r-j,s-j}^\alpha(w)} .
$$
将此正定核分别与 $R_{r-j,s-j}^\alpha$ 在 $\nu_\alpha$ 上配对两次，由正交性得到 $q_j\ge0$。最后由最高系数消元所得的 $q_j$ 在 $\alpha=1$ 连续，取极限包括端点。这证明了 (2)。
