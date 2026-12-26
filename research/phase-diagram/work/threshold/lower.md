# 正密度时单根余轴的质量在化学势尺度上

研究推导，待复核。取三维最近邻零场球面模型，任意固定有限 $N\ge3$ 和 $\beta>0$。沿[单点磁隙](facet.md)的记号，平面化学势 $\mu>0$，要求体增压 $g(\mu)>0$。在各宽度取任一最优荷 $q_L$，随宽度取子列使 $q_L/L^2\to x$，并使[平面升荷二点](facet.md)和[单根余轴二点](odd.md)的每个固定时间矩有极限。定义两者的时间质量分别为 $m_+,\tau_U$。这里 $U$ 是任一根垂直于活动平面的实轴。

## 结论

$$
   \boxed{\quad
        \mu\le\tau_U\le\mu+m_+
                 \le\max\{2\mu,\,3(\mu-g(\mu)/x)\}<3\mu .
    \quad}                                                         \tag{1}
$$
特别，只要从 $\mu$ 向右出发没有斜率 $x$ 的正长仿射段，就有 $\tau_U=\mu$，并且 $E_L(q_L+1)-E_L(q_L)\to\mu$。这里先送横宽，质量由单点 $U$ 插入的极限谱读出。适用范围包括零场磁化率发散点的每个 $\mu>0$，见[零增压区](../../../ising-to-o-n/work/continuity/charge-mass.md)。三分量时也只需现有的一根余轴。

由最优性、[余轴奇空间首值](../../../ising-to-o-n/work/continuity/charge-face.md#奇扇区的首值)，每个有限宽度的中性奇转移范数是
$\exp[-(E_L(q_L+1)-E_L(q_L))]\le e^{-\mu}$，给出第一步和取等时的差分收敛。最后一步来自[局部磁隙给仿射段](facet.md#结论)。事实上 $x\ge g(\mu)/\mu>0$，若 $2\mu\le2t\le\mu+m_+$，在 $t,2t$ 使用斜率 $x$ 的同一直线，由[倍增式](../../../ising-to-o-n/work/continuity/charge-ordered.md#一同时放大角偏移和单点扰动) $g(2t)\ge4g(t)$ 得 $2t\le 3(\mu-g(\mu)/x)$。下面证明核心上界 $\tau_U\le\mu+m_+$。

## 远处的降荷转动

省略宽度下标。写 $V$ 为一层横作用，$M=e^{V/2}$，$C_\mu$ 为偏移纵卷积，
$$
     W=M C_\mu^{1/2}/\sqrt{\lambda_L^\mu},\qquad
     P=WW^*,\qquad \widetilde P=W^*W,\qquad
     \Phi=W^*\psi,\qquad \psi=W\Phi.
$$
$\psi,\Phi$ 是自旋层及纵边中点的单位首态。固定一个局部中点算子 $A$，在支撑上为球面多项式之间的有限秩算子，在其余点取恒等，升荷一且关于 $U$ 为偶。记 $\chi=A\Phi$。

取远处边长 $R$ 的水平正方形 $S_R$，例如角点 $(R,R)$，与 $A$ 的支撑及其相邻边相离。令
$$
 \eta=\mathbf1_{S_R}/R,\qquad
 B=\sum_j \eta_j(z_j\partial_{U_j}-2U_j\partial_{\bar z_j}),
 \qquad Y=Q_{S_R}/R^2 .
$$
则 $B$ 升一荷，$B^*$ 降一荷，$[B,B^*]=2Y$。下文 $o_A(1)$ 指先取宽度上极限，再送 $R\to\infty$ 后消失的量，保持 $A$ 固定。

有仅依赖 $\beta,N,\mu$ 的正数 $c,C$ 使
$$
   \langle\chi,Y\chi\rangle\ge c\|\chi\|^2-o_A(1),
                  \qquad \|Y\chi\|\le C\|\chi\|+o_A(1).              \tag{2}
$$
确实由[标量密度的可能极限](../../../ising-to-o-n/work/continuity/charge-order.md#二标量密度的可能极限)，$\Phi$ 中 $Y$ 的每个联合放大极限都支于紧区间 $\partial g(\mu)\subset[g(\mu)/\mu,\infty)$。这里可以取一个平面，因为在固定荷上化学势不改变中点首向量。由[局部平滑界 (4)](odd.md#去掉局部截断并传到中点)单点荷有一致有界的四阶矩，故它们的平均也有。取严格包含该区间的 $[c,C]\subset(0,\infty)$，外部的二阶矩趋零。$A$ 与 $Y$ 对易，尾部允许乘 $\|A\|^2$，得到 (2)。

用[中点双重交换子 (3)](../../../ising-to-o-n/work/continuity/charge-wave.md#二两个精确的和式)并保留该证明中扣掉的两项平方，得到
$$
       \|B\Phi\|^2+\|(BV)\psi\|^2+\|(B^*V)\psi\|^2
                   \le C_\mu\beta\,\mathcal E(\eta)=O_\mu(1/R).
                                                                    \tag{3}
$$
$BV,B^*V$ 表对横作用作微分后所得的乘子。这里升荷奇空间在无偏移的转移除以 $\lambda_{q_L}$ 后范数至多为 $e^{-2\mu}$，而降荷奇空间至多为一。横作用微分平方的积分恰用 $|\psi|^2$。由支撑相离，$\|B\chi\|=o_A(1)$，故
$$
               \|B^*\chi\|^2=2\langle\chi,Y\chi\rangle+o_A(1).      \tag{4}
$$

## 把时间谱搬到中性奇空间

由于 $B^*$ 与未偏移纵卷积对易，且降一荷，有
$$
   \widetilde P B^*
        =e^{-\mu} B^*\widetilde P-e^{-\mu/2}W^*(B^*V) W .
$$
对 $B$ 把 $\mu$ 的符号互换于两个标量因子。若 $S$ 是 $A$ 的固定支撑，则
$$
       W\chi=H_A\psi,\qquad
       H_A=M(C_{\mu,S}^{1/2}A C_{\mu,S}^{-1/2})M^{-1}.
$$
括号内有界，因为 $A$ 的有限秩展开只读有限个球谐级。共轭中只保留与 $S$ 相接的横边，$H_A$ 仍为固定有界局部算子，与远处的 $B^*V,BV$ 对易。由 (3) 及 $\|W\|=1$，
$$
  \|(\widetilde P B^*-e^{-\mu}B^*\widetilde P)\chi\|
                        +\|B\widetilde P\chi\|=o_A(1).             \tag{5}
$$
又 $[Y,\widetilde P]=W^*(YV)W$，$YV$ 的上确界至多为 $C\beta/R$，只须计正方形的穿边。

对任意 $a\in[0,1]$，写 $r=(\widetilde P-a)\chi$。由 (2)、(5) 及上面的交换子界，
$$
    \|Yr\|\le2C\|\chi\|+o_A(1),\qquad \|Br\|=o_A(1),
       \qquad \|B^* r\|^2\le4C\|r\|\|\chi\|+o_A(1).
$$
对 $B^*\chi$ 使用[中性奇试验的支撑上界 (1)](odd.md)，此时每个 $R$ 先固定，$B^* A$ 正是局部转动微分乘不交的有界算子。用 (4)、(5) 从上下两面估计 $\|(\widetilde P-e^{-\mu}a)B^*\chi\|^2$，得到
$$
       2c(e^{-\mu}a-e^{-\tau_U})_+^2\|\chi\|^2
                    \le 4C\|r\|\|\chi\|+o_A(1).                   \tag{6}
$$
常数 $c,C$ 独立于所试的局部算子。

## 局部算子逼近指定谱段

设 $\nu_+$ 是 $C_+$ 的极限谱测度。给定任一 $a>0$ 在其支撑内和任意 $\epsilon>0$，可选上述 $A$ 使充分大宽度时
$$
                   \|\chi\|\ge 1/2,\qquad
                   \|(\widetilde P-a)\chi\|\le\epsilon .
$$
事实上 $W^* z_i\psi$ 对 $\widetilde P$ 的谱测度弱收敛到 $t\,d\nu_+(t)$。取 $a$ 的小邻域内支撑的连续函数，在此极限测度中均方归一，再作一致多项式逼近即可，只需说明所得向量能按范数一致于宽度地由 $A\Phi$ 逼近。

从中点到自旋层用 $W A\Phi=H_A\psi$。反过来对固定有界局部算子 $H$，取 $S$ 包含其支撑及所有相邻点，则
$$
         W^* H\psi=C_{\mu,S}^{1/2}(M H M^{-1})C_{\mu,S}^{-1/2}\Phi .
$$
等式右端前两因子的乘积在 $S$ 上紧，可按范数用有限级的球谐矩阵逼近，误差由[局部平滑界 (4)](odd.md#去掉局部截断并传到中点)一致控制。截断后的矩阵再乘右侧逆仍为有限秩球面多项式算子。每次截断可保持荷差与反号奇偶。因 $W,W^*$ 为压缩，有限步交替即得所需的逼近。

把这样的 $A$ 用于 (6)，依次取宽度极限、送远处方窗放大、令 $\epsilon\downarrow0$，即得 $e^{-\mu}a\le e^{-\tau_U}$。取谱支撑上端完成 (1)。

本页给出固定温度下一份真实余轴二点的质量尺度。它尚未比较同一余轴环境在两个温度的响应。
