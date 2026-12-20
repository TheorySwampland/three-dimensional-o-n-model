# 用两个球面自旋实现旋转不变的软约束

本页和[频数分组](gate.md)、[分组路径](route.md)、[单点条件有界的反例](bounded.md)给出[轨道构造](orbit.md)的加强。目标是在保留实际层间核的同时，让层内单点条件密度相对于球面先验有与截面无关的上下界。本页只选若干固定的两点概率，用于所有截面。固定 $N\ge2$、$\beta>0$。

## 一　正核特征与转移

在 $E=S^{N-1}\times S^{N-1}$ 上写 $x=(x_1,x_2)$，取
$$
 k(x,y)=\exp\{\beta(x_1\cdot y_1+x_2\cdot y_2-2)\}
          =\langle\psi_x,\psi_y\rangle .
$$
实 Hilbert 空间中的特征向量可取
$$
       \psi_x=e^{-\beta}\bigoplus_{i,j\ge0}
           \sqrt{\frac{\beta^{i+j}}{i!j!}}\,x_1^{\otimes i}\otimes x_2^{\otimes j}.
$$
其范数为一，任何固定阶导数的级数局部一致收敛。对非零有限正测度 $\mu$ 定义
$$
        A_\mu=\int |\psi_x\rangle\langle\psi_x|\,d\mu(x),
                \qquad b_\mu=\int\psi_x\,d\mu(x).
$$
特征空间取由上述向量张成的闭空间。若 $W_\mu f=\int\psi_x f(x)d\mu(x)$，则
$A_\mu=W_\mu W_\mu^*$，$W_\mu^*W_\mu$ 是以 $\mu$ 为参考的转移 $k$。严格正核使首值单纯，首向量可取为正系数积分 $\int\psi_x f(x)d\mu(x)$，$f>0$。将测度乘常数可令 $\|A_\mu\|=1$，本页所有测度都按此归一，首向量 $v_\mu$ 取单位长度和上述符号。此时
$$
          v_\mu=b_{h_\mu\mu},\qquad
          h_\mu(x)=\langle\psi_x,v_\mu\rangle>0 .
$$
对于两份测度，$\|A_\mu^{1/2}A_\nu^{1/2}\|$ 等于从 $L^2(\nu)$ 到 $L^2(\mu)$ 的交叉核 $k$ 的算子范数，对 $W_\mu,W_\nu$ 作极分解即得。

多个位置上用特征的张量积。$A,b$ 在乘积测度下为相应的张量积，对测度均为线性。端权已吸入层测度、柱长为 $n\ge1$ 时配分为 $\langle b_\mu,A_\mu^{n-1}b_\mu\rangle$。在特征向量、正系数积分之间插入任意一串正测度的 $A$，所得标量都非负，因为展开后只涉及 $k$ 的正值。

## 二　选三种固定测度

存在整体 $O(N)$ 不变的测度 $\mu_+,\mu_-,\mu_0$，相对于两个独立球面均匀概率有严格正光滑密度。$\mu_+,\mu_-$ 由反转第二个自旋互换，$\mu_0$ 在此反转下不变。将相应算子和首向量下标简写为 $+,-,0$。令
$$
    s=\|A_+^{1/2}A_-^{1/2}\|,\qquad
    a=\langle v_+,A_0v_-\rangle,\qquad
    b=\langle v_+,A_0v_+\rangle=\langle v_-,A_0v_-\rangle .
$$
这些数满足
$$
             0<s<1,\qquad 0<a\le b\le1,\qquad s b<a^2 .           \tag{1}
$$

先取 $\omega_t$ 为内积 $x_1\cdot x_2=t$ 的均匀旋转轨道概率，$-1<t<1$。记
$$
        g(t,u)=\iint k(x,y)\,d\omega_t(x)d\omega_u(y),
        \quad r(t,u)=g(t,u)/\sqrt{g(t,t)g(u,u)} .
$$
由于单侧积分在另一轨道上为常数，$\omega_t/g(t,t)$ 是所需的首值归一化，首向量是 $v(t)=b_{\omega_t}/\sqrt{g(t,t)}$。两个轨道间的交叉算子范数为 $r(t,u)$，因为其常函数是相应的奇异向量，且由条件 Cauchy 得范数上界。又 $\langle v(t),v(u)\rangle=r(t,u)$。

曲线 $v(t)$ 光滑，直接用代表 $(e_1,t e_1+\sqrt{1-t^2}e_2)$ 对共同旋转积分即可。$v'(0)\ne0$，因为在 $(i,j)=(1,1)$ 分量取迹给出常数倍的 $t/\sqrt{g(t,t)}$。于是取 $c=\|v'(0)\|^2/2>0$，
$$
     r(t,-t)=1-4ct^2+o(t^2),\qquad r(t,0)=1-ct^2+o(t^2).
$$
对 $+, -,0$ 先取小的固定 $t,-t,0$，则 $s=r(t,-t)$ 且 $a=b=r(t,0)^2$，后者因 $v(\pm t)$ 对零轨道特征的内积固定。故 $s<r(t,0)^2$ 给出 (1) 的严格部分。

将这三份轨道概率各自换成密度正比于 $\exp[-M(x_1\cdot x_2-t')^2]$ 的测度，$t'=t,-t,0$，再归一首值。它们在 $M\to\infty$ 时趋于相应的归一化轨道测度。事实上球面独立内积在 $(-1,1)$ 内有连续正密度，条件分布正是相应轨道。$A_\mu,b_\mu$ 随测度弱收敛而范数收敛，用紧集上连续向量值函数的有限和逼近即可。首值单纯故首向量连续，取正算子平方根也范数连续。于是可固定足够大但**不随 $L$ 增长**的 $M$ 得 (1)。非严格部分由正算子 Cauchy 和反转对称性保持。

## 三　选择端部辅助测度

还存在两种首值归一、严格正光滑、整体旋转不变的测度 $\rho,\tau$，令
$$
   H=A_\rho,\quad J=A_\tau,\quad v=v_\rho,\quad
   a_*=\langle v,b_\tau\rangle,\quad
   A=\log\frac{a_*}{\|b_\rho\|},\qquad
   B=\log\frac{\|b_\tau\|}{a_*}.
$$
则
$$
                             A>10B,\qquad B\ge0.                    \tag{2}
$$
这些辅助测度使某一类层在端部积分中有较大贡献，但可以压低在内部插入同一类层的权。

仍先用轨道。对 $0<u<1$，
$$
  g(u,u)=e^{-2\beta}\int_{O(N)}
     e^{\beta[(1+u)O_{11}+(1-u)O_{22}]}\,dO ,
$$
这是因为 $x_1x_1^{\mathsf T}+x_2x_2^{\mathsf T}$ 的两个非零本征值为 $1+u,1-u$。右端关于 $u$ 偶且严格凸，二次求导时 $O_{11}-O_{22}$ 不恒为零。因此在任意 $u_0\in(0,1)$ 处导数为正。对 $\rho,\tau$ 先取参数 $u_0+\delta,u_0$ 的归一轨道测度。此时
$$
       B=-\log r(u_0+\delta,u_0)=O(\delta^2),\qquad
       A=\tfrac12\log\frac{g(u_0+\delta,u_0+\delta)}{g(u_0,u_0)}-B .
$$
取 $\delta>0$ 充分小得 (2)，再同第二节用固定大 $M$ 软化，严格不等式保留。

## 四　标志读数

另取两份同类正光滑测度 $\mu_{\rm out},\mu_{\rm in}$，算子为 $H_{\rm out},H_{\rm in}$，令 $v_{\rm out}$ 为前者的单位正首向量，$h_{\rm out}(x)=\langle \psi_x,v_{\rm out}\rangle$。考虑两点对 $x,y$ 的联合律
$$
             dP(x,y)\propto h_{\rm out}(x)\,k(x,y)\,h_{\rm out}(y)
                                     \,d\mu_{\rm out}(x)d\mu_{\rm in}(y) .
$$
可以使 $\mathbb E_P(x_1\cdot x_2)>1/2$ 且 $\mathbb E_P(y_1\cdot y_2)<-1/2$。只须先取内积为 $3/4,-3/4$ 的轨道再固定充分好的软化。这里 $x$ 将读到中心邻层，$y$ 将读到中心。因整体对称，单个自旋本身始终为均匀球面律。
