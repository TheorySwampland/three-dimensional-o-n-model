# 单个复坐标的相位速度可以按次数分量截断

[全纯梯度](fock.md)中两组端点的速度原先来自非负路径递推，未截断的系数可能很大。以下给出另外一组精确速度。它不使用路径递推，逐单项式只保留一个复坐标的次数支撑中与本端相连的部分。为同时处理两端，取两根斜交的实轴，各自只转动一条垂直于另一实轴的复直线。

## 有限图上的精确截断

有限二分图的各点有四维单位自旋，取两个复坐标 $z_i=(z_{i1},z_{i2})$，在一侧 $\mathcal B$ 直接用原坐标，另一侧 $\mathcal A$ 用复共轭。相应记 $\sigma_i=1,-1$。给定实场 $H_i\in\mathbb R^2$ 作用于两个复坐标的实部，边强 $2b_{ij}\ge0$。写
$$
 E=\exp\bigg(\sum_{\{i,j\}} b_{ij}z_i\cdot z_j
                         +\frac12\sum_i H_i\cdot z_i\bigg),\qquad
 D_{i,a}=\partial_{i,a}-\sum_j b_{ij}z_{ja}-H_{ia}/2 .
$$
内积以独立均匀球面概率作积分；$\mathcal Z=\|E\|^2$，实际自旋律的密度为 $|E|^2/\mathcal Z$。用 $M_{i,a}$ 记坐标乘法，$\Pi$ 为全纯闭包上的正交投影。

对每个单项式 $z^n$，记 $p_i=n_{i1}$、$\nu_i=n_{i1}+n_{i2}$。取正强度边图中由 $p_i>0$ 的点诱导的子图。令 $\theta_i(n)$ 是 $i$ 在此子图中且所在连通分量包含某个 $H_{j1}\ne0$ 的点的指标。将它也记作全纯空间的对角算子。定义
$$
      F=\sum_i H_{i1}\,\sigma_i\Im z_{i1},\quad P=\Pi(F E),\qquad
            \xi_i=-\mathrm i\sigma_i M_{i,1}^*\theta_i E .
$$
则有
$$
 \boxed{\quad
     \sum_i D_{i,1}^*\xi_i=P,\qquad
     \frac{\|\xi_i\|^2}{\mathcal Z}
            =\mathbb E_n\left[\frac{p_i}{\nu_i+1}\theta_i\right]
            \le\mathbb P_n(\theta_i=1).
       \quad}                                                       \tag{1}
$$
这里次数律是
$$
    \mathbb P_n(n)
       =\frac{|[z^n]E|^2}{\mathcal Z}
                         \prod_i\frac{p_i!(\nu_i-p_i)!}{(\nu_i+1)!}.
$$
即使第二坐标的场任意变号也成立。

**证明。** 省去下标 $1$。在 $z^n$ 上有
$$
   M_i^* z^n=\frac{p_i}{\nu_i+1}z^{n-e_i},\qquad
   \partial_i^* M_i^*z^n=p_i z^n
$$
其中 $e_i$ 只改第一坐标次数。第一式给出范数等号。把 $D_i^* M_i^*\theta_i E$ 展开后按 $\sigma_i$ 求和。边 $ij$ 对应的两项含
$M_i^*M_j^*(\theta_i-\theta_j)$，恰为零，因为 $p_i p_j>0$ 时两指标相同。场项中 $H_{i1} M_i^*\theta_i E=H_{i1} M_i^*E$。

再看余下的 $\sum_i\sigma_i p_i\theta_i(n)$。只要 $[z^n]E\ne0$，$p$ 可以由边重数和场腿重数形成，每条普通边给两端各一次，每个场腿给本点一次。若次数支撑的一个连通分量不含场点，该分量内 $\sum_i\sigma_i p_i=0$。故上述和等于未截断的 $\sum_i\sigma_i p_i$。后者作用于 $E$ 时由 $D_i E=0$ 等于 $\tfrac12\sum_i\sigma_i H_{i1}M_i E$。合并三项再乘 $-\mathrm i$，由投影公式得到 (1)。对角截断保留总次数所有阶的定义域，故在指数级数上作这些运算没有闭包问题。

更一般地，也可以在无场分量上取任意只依赖次数表且在该分量内恒定的乘子，只要相应向量在定义域内。直接取零给出 (1) 中最小的逐项成本。这里的分量只看第一种次数，第二种次数非零不能替代第一种次数。

## 两组独立端点

取 $0<c<1$，$s=\sqrt{1-c^2}$。实平面的端场方向和相位旋转方向分别取为
$$
 p=(1,0),\qquad q=(c,s),\qquad
 v=(s,-c),\qquad w=(0,1).
$$
在本节 $p,q$ 表示方向。令 $H_i=l_i p+r_i q$，$l,r\ge0$ 支撑分离。对任意实方向 $u$，记 $Y_i^u=\sigma_i\Im(u\cdot z_i)$，$K_{ij}$ 为任一单位虚方向的二点。两个虚方向都无场且等价，故
$$
     F_L=s\sum_i l_i Y_i^v,\qquad F_R=s\sum_i r_i Y_i^w,\qquad
               \mathbb E_\mu F_L F_R=-cs^2 l^\mathsf T K r .
$$
在基 $(v,q)$ 中用 (1) 时，第一实轴场是 $s l$，第二实轴场是 $cl+r$。在基 $(w,p)$ 中则分别为 $sr,l+cr$。两个基只在内部作正交变换，使用同一个全纯空间和同一对微分的平方和。令 $d_i^L,d_i^R$ 为这两次 (1) 给出的范数平方除以 $\mathcal Z$。它们所用的两个次数律可以不同，无需耦合。

设边只在同层或相邻层，源之间有一段长度 $n\ge32$ 的无源带 $B$，耦合 $2b_{ij}=\lambda_i\lambda_j J^0_{ij}$，$0<\lambda_i\le1$，$J^0$ 的行和有固定上界。则
$$
 \boxed{\quad n^2 l^\mathsf T K r
          \le C_c\sqrt{\sum_{i\in B}\lambda_i d_i^L
                             \sum_{i\in B}\lambda_i d_i^R} .\quad}     \tag{2}
$$
事实上两端的投影 $P_L,P_R$ 交量仍是原交量，因为它们的支撑分离，见[投影公式 (1)](fock.md#波函数和端点投影)。每个端的全纯梯度只支在本端及其一步邻域，这是坐标乘法和伴随的局部交换子。将[错开截断的估计 (3)](fock.md#两个全纯测试的必要代价)应用于 $P_L,P_R$，中段取速率 $\lambda_i^{-1}$，其余点速率送到无穷。[带权两步比较](fock.md#原柱上的判据)不涉及场的方向。把 (1) 的散度解代入负一次范数的上界即得 (2)。这些论证只要求两个端点各自一组解，不要求实方向 $p,q$ 相同。

## 在普通自由柱上的读法

在[中段输运的实际样本](../infrared/hodge.md#两个不同平面的整体旋转)中，取同样的 $N\ge5$、$m_*=0$、$a,b>0$、$a^2+b^2=1$，两端向量方向改成 $aX+bp,aX+bq$，其中 $X$ 垂直于前述四维空间。仍只在中段加 $X$ 向小场。该文样本的存在证明只用三条实受场轴、两条未受场轴，端场在 $X$ 上的正投影为 $a$，因而完全相同。具体地，两端锁定时方向各自固定，混合偏导由全柱横核 $K^0$ 支配，在 $X$ 与任一虚方向作容量比较不改变 $p,q$ 项。得到原端场标量表 $L,R$ 满足
$$
    c_0 A/(n\log(2n))\le \Gamma=b^2 L^\mathsf T K^0 R,\qquad
    \sum_{i\in B} b(K^0(L+R))_i
                     \le C n^2\Gamma/b_n,\qquad b_n\to\infty .
$$
此处 $n$ 与无源带长度同阶，$A$ 为横截面积，所称无源只针对四维空间。

固定四维空间以外的投影，剩余半径记作 $\lambda_i$。条件图上用 $l_i=b\lambda_iL_i,\ r_i=b\lambda_i R_i$。横线表示对投影环境平均，故 $\overline{l^\mathsf T K r}=\Gamma$。由 (2)，一旦固定中心异常，必须有
$$
 \boxed{\quad
    \overline{\sum_{i\in B}\lambda_i(d_i^L+d_i^R)}
        \ge c' n^2\Gamma
        \ge c'' b_n \sum_{i\in B} b(K^0(L+R))_i .\quad}              \tag{3}
$$
左侧可只用各自单个复坐标的触端分量概率作上界。若能按原图的一阶磁化总和给出常数倍的上界，就排除了这种异常。

(1) 的触端事件要求支撑点间有原图的边，并未要求这条边实际有正重数。即使第一种次数由一些短圈贡献，短圈彼此邻接也能形成长连通分量。因此 (3) 还不能由配对开路的单点命中概率直接排除。
