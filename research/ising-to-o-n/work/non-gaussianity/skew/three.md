# 在受益块中多留一根横轴

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定有限整数 $N\ge4$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，也可取任一 $m_\beta=0$ 的正温度参数。对固定实对称无迹矩阵 $D$ 的[相对压强](potential.md#用二维受益块把齐次振幅响应推进到三十二分之一次幂)，有
$$
         \boxed{\qquad
             P_D(h)\lesssim_D |h|^{1+2/61},\qquad
                    |P'_{D,\pm}(h)|\lesssim_D |h|^{2/61}
                              \qquad (|h|\le1).
                \qquad}                                             \tag{1}
$$
三分量仍可用[二维受益块的 $1/32$](potential.md)。这里保留第三根受益轴，为给定投影后的横向核支付四阶矩，因此不要求整个振幅分块满足格条件。原来一般分量的[光滑投影压强](../../uniform-phase-diagram/center/pressure.md#结论)结合[状态方程](../../uniform-phase-diagram/ordering/bubble.md#结论)给出 $1/125$。该改进仍不足以推出所需的磁场非高斯性。

## 三根轴与两个参数

取三维块 $A$，选其内一组正交轴 $X,Z,Z'$，其余分量组成 $B$。置
$$
 q_i=|P_A s_i|^2-3/N=(N-3)/N-|P_B s_i|^2,\qquad
 p_L(h,t)=L^{-3}\log\mathbb E_L\exp\left[\sum_i(hq_i+t X_i)\right],
$$
其中原图为边长 $L$ 的偶周期立方体，体积 $V=L^3$。本页取 $h\ge0,t>0$，以 $\mu$ 表这份双场律。记 $m=\partial_t p_L$，$G_{ij}=\mu(Z_i Z_j)$，$c=t\sum_j G_{0j}^2$。有
$$
              c\le C\sqrt{tm}+m^2/(tV).                            \tag{2}
$$
事实上只需在 $XZ$ 平面作共同旋转，$\sum_j G_{ij}=m/t$，并用[横向平方和 (3)](../../uniform-phase-diagram/ordering/bubble.md#一正场周期图上的横向平方和)。非零动量的高斯支配仍成立，见[双场下 (4)](field.md#在振幅场上叠加磁场)中的说明。

下面证明
$$
     \boxed{\qquad
          0\le\partial_h^2 p_L(h,t)
               \le \frac{C_N}{t}
                           \left[c^{1/9}+(h/t)^2 c\right].
              \qquad}                                               \tag{3}
$$

## 隐转动和标记的四阶矩

给定所有 $XZ$ 平面以外的分量 $y$，含 $Z'$，以 $\langle\cdot\rangle$ 表 $XZ$ 条件圆周图的期望。由于 $h q_i$ 只读 $B$，它不改变给定后的律。保留实际半径，取
$$
 \begin{aligned}
    m_i&=\langle X_i\rangle,& K_{ij}&=\langle Z_i Z_j\rangle,\\
    M_{ij}&=\langle X_i X_j-Z_i Z_j\rangle,& A_i&=M_{ii},\\
    H_{ij}&=\langle X_i Z_i Z_j\rangle,& R_{ij}&=H_{ij}^2/M_{ij}.
 \end{aligned}
$$
$H_{ij}\ge0,\ t\sum_j H_{ij}=A_i,\ A_i\le m_i^2$，由[条件圆周 (3)–(4)](../../uniform-phase-diagram/arm/rotation.md#一条件圆周的三个读数)及该处使用的半正定性。几乎处处所有分母正。

这里仍有
$$
         2\mu K_{ij}^4\le
                       \mu(Z_i Z'_i Z_j Z'_j)\le G_{ij}^2 .
                                                                    \tag{4}
$$
左边按[给定投影后的四次矩](../../uniform-phase-diagram/arm/conditional.md#一两条路都避开场)在圆周内保留两条不接 $t$ 场的指定路。将其恢复到全图时，标记路原来都用 $Z$ 轴。$-h|P_Bs|^2$ 只改变每点给各色幂次的积分，且对 $XZ Z'$ 三维块仍旋转不变。更具体地，可先固定各点的 $B$ 投影。余下三轴是半径可变、场沿 $X$ 的三维自旋图。在该图上按原文[恢复可见轴](../../uniform-phase-diagram/arm/conditional.md#二恢复可见轴)的球面配对把第二条路换为 $Z'$，每个标签保留原来的半径因子即可。两条指定路由颜色强制连接。再按 $B$ 投影的边缘平均得左不等式。

右边改用 $Z,Z'$ 为两个荷轴，$tX$ 为实的其它轴场，$h$ 场按 $-h|P_Bs|^2$ 放入[两种荷源 (2)–(3)](../../continuity/cone-source.md#两个独立荷源及定向作用)。与[横向双路 (2)](../../phase-diagram/infinite.md#二闭标记同环的上界)的负根论证相同，对 $z=Z+\mathrm i Z'$ 有
$\mu(z_i^2\bar z_j^2)\le2\mu(z_i\bar z_j)^2$。由 $ZZ'$ 旋转对称即得 (4)。

因此[条件圆周对二阶导数的估计 (5)](../../uniform-phase-diagram/arm/rotation.md#二对二阶导数的系数)给
$$
                         t\mu\sum_j R_{ij}\le C c^{1/9}.
                                                                    \tag{5}
$$
该证明在取条件量的平均时仅用 (4) 和 $t\mu\sum_j K_{ij}/m_j=1$，后式由 $t\sum_j K_{ij}=m_i$ 及平移不变性。

## 转动可见轴时的额外一项

任取 $B$ 内一根坐标 $Y$，令 $F=\frac12\sum_iY_i^2$。对全体可见坐标 $y$ 用[投影算子与平方恒等式 (6)–(7)](../../center-kernel/projection.md#三梯度方程给出的平方恒等式)。单点势 $-h|P_Bs|^2$ 对可见坐标凹。写 $w_i=\partial_{Y_i}\psi$，$\psi$ 为光滑测试，则
$$
 \begin{aligned}
      \mu(F\mathcal L\psi)&=\sum_i\mu(X_i Y_i w_i),\\
      \|\mathcal L\psi\|_2^2
               &\ge\mu\left[\sum_i t m_i w_i^2+
                         \sum_{ij}M_{ij}(\partial_{Y_j}w_i)^2\right].
 \end{aligned}
$$
作 $\delta Y_i=Z_i,\ \delta Z_i=-Y_i$ 的共同转动，作用于 $X_iZ_i w_i$ 再积分。普通场不变，振幅势的导数是 $-2h\sum_j Y_jZ_j$。于是
$$
        \mu(F\mathcal L\psi)=
            \mu\sum_{ij}H_{ij}\partial_{Y_j} w_i
                -2h\,\mu\sum_{ij}H_{ij}Y_j w_i .
$$
第一项按 $M_{ij}$ 加权 Cauchy，由 (5) 上控为 $C\sqrt{V c^{1/9}/t}\,\|\mathcal L\psi\|_2$。第二项还须保留可见轴的相关性。

给定 $XZ$ 各点的平方振幅 $r_i^2=X_i^2+Z_i^2$。$H,K,m_i$ 都是这份表的函数。其余坐标组成以 $\sqrt{1-r_i^2}$ 为半径、带负二次场 $-h|P_Bs_i|^2$ 的铁磁图。令
$$
 C_{jk}=\mu(Z'_j Z'_k\mid r),\qquad
                 W_i=\sum_j H_{ij}Y_j .
$$
$C$ 是逐项非负的半正定矩阵。$Z'$ 没有场，由[实向量场的空轴估计 (1)](../../continuity/real-wick.md#被标记的一条路)，有 $|\mu(Y_jY_k\mid r)|\le C_{jk}$。确实可在该余图的单位球面上先把每条边乘两端半径、负二次场乘本点半径平方，最后再乘回两个读数的半径。结合 $0\le H_{ij}\le m_i K_{ij}$ 得
$$
 \begin{aligned}
 \mu\sum_i\frac{W_i^2}{m_i}
     &\le \mu\sum_{ijk} m_i K_{ij} K_{ik} C_{jk}
                  \le \mu\operatorname{Tr}(K^2 C)
                  \le t^{-1}\mu\operatorname{Tr}(K C)\\
     &=t^{-1}\sum_{jk}\mu(Z_j Z'_j Z_k Z'_k)
                  \le V c/t^2 .                                   \tag{6}
 \end{aligned}
$$
第三步因为 $K$ 半正定，行和 $m_i/t\le 1/t$，故 $K^2\preceq K/t$。等式用两块给定振幅后的独立性，末步用 (4)。这里 $K^2$ 是矩阵乘积。

因此在额外项按 $t m_i$ 加权 Cauchy，得上界 $2h\sqrt{V c/t^3}\,\|\mathcal L\psi\|_2$。该算子的[像稠密](../../center-kernel/projection.md#四像的稠密性)，所以得到 $F$ 的方差界。将 $B$ 中各坐标的界加上，使用平方范数三角及 $V\partial_h^2 p_L=\operatorname{Var}_\mu\sum_i |P_Bs_i|^2$，得到 (3)。

## 选磁场

用 $P(h)=\lim_L p_L(h,0)$、$\alpha=1/125$。固定 $0<h\le1$，置
$$
                  t=h^{125/122},\qquad
                  M=C t^\alpha+\frac{P(2h)}{2t}.
$$
与[双场凸性](field.md#凸性闭合)相同，对于 $0\le u\le h$ 有
$$
      m_L(u,t)\le \frac{p_L(0,4t)+p_L(2h,0)}{2t},
              \qquad
      \limsup_L\sup_{0\le u\le h}m_L(u,t)\le M .
$$
这里用[状态方程及局部二荷 (1)](../../uniform-phase-diagram/ordering/bubble.md#结论)。同一处给 $\lim_L p_L(0,t)\le C t^{1+\alpha}$ 和 $\lim_L\partial_h p_L(0,t)\le C t^{4\alpha}$，后式在零振幅场由其它轴旋转对称性得到。于是由 $p_L(h,0)\le p_L(h,t)$，在第二变量固定为 $t$ 时对第一变量从零积分两次，按 (2)–(3) 有
$$
 P(h)\le C\left[
        t^{1+\alpha}+h t^{4\alpha}
         +\frac{h^2}{t}(tM)^{1/18}
         +\frac{h^4}{t^3}(tM)^{1/2}\right].                               \tag{7}
$$
固定 $h,t$ 送体积后 (2) 的零频率误差消失。

取 $p=1+2/61=126/122$。若 $P(2h)\le K(2h)^p$，则 $M\le C(1+K)h^{1/122}$，(7) 中四项的 $h$ 次数分别为
$$
        p,\qquad 1+4/122=p,\qquad 119/122+7/122=p,\qquad
                         113/122+63/122=176/122>p .
$$
所以 $P(h)\le C'(1+K)^{1/2} h^p$。取 $K$ 充分大，以 $1\le h\le2$ 上的平凡上界为起点，递推得 $P(h)\lesssim h^p$。

最后在固定正交基中用 $Q_a=(s^a)^2-1/N$。对每个 $a$ 有
$$
        \sum_{\substack{b<c\\b,c\ne a}}(Q_a+Q_b+Q_c)
                           =\frac{(N-2)(N-3)}2 Q_a .
$$
所以对 $D$ 和 $-D$ 的特征基，均可按[无迹分解](potential.md#任意无迹二次型)用有限份三维块的正场压强。两侧的导数界再取割线即可。这就证明 (1)。
