# 用磁词校准驻定标记的单点比例

**模型无关的条件定理，研究推导待复核。** 目标为[固定两点的比较 (6)](../relative/README.md#固定两点的比较)的互易式。沿用 Ising 的[分阶上升](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/Spatial/ArcInduction.lean)。这里保留有限个磁标签，以同一离散倍率作用于**所有点**，消去原来须由[单腿估计](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/Spatial/ArcLegEstimate.lean)确定的局部误差。不要求高阶系数的反射正性，不要求插入响应的局部矩阵与倍率矩阵预先满足交换子公式。

## 两类标签

取 $\mathbb k=\mathbb R$ 或 $\mathbb C$，$A_j=\mathbb k[t]/(t^{j+1})$，$0\le j\le m$。实基场在后一种情形复线性扩张，配对均为双线性。给两个有限维标签空间 $E,M$，实维数权分别为 $3,\Delta$，记为 $\delta_i$。$M$ 是磁标签，$E$ 为边缘标量。约定 $b>1,\ h=\log b$。在 $A_j$ 上有与截断相容的矩阵 $N_E,N_M$，常数项零，$N_M$ 为标量。$U_i=e^{hN_i}$，符号由下式固定。

在三维的互异点 $X=(x_i)$ 上有连续、对称、多线性的联合核 $K^j(X;u)$，$u_i$ 取相应标签的 $A_j$ 扩张。要求与截断相容，且
$$
           K^j(bX;u)=b^{-\sum_i\delta_i} K^j(X;(U_i u_i)_i).
                                                                    \tag{1}
$$
只用至少二点、至多 $m-j+2$ 枚 $E$ 和至多 $l$ 枚 $M$ 的核，$l\ge2$ 固定。零阶是标量共形核，磁二点非零，并有
$$
            K^0(X;a,u_1,\ldots,u_q)=0
            \quad\text{对所有 }1\le q\le l,\ u_i\in M,\ X
            \qquad\Longrightarrow\qquad a=0 \quad(a\in E).         \tag{2}
$$
这在 $E$ 单射地表示为真实磁场径向空间的能量三标量时成立。用球外互离磁词检验球心的 $a$，由[球反射空间的生成](../stress/fusion.md#只假定共形子列时)和正能级与真空正交即得全体检验分离。有限维使有限多个词便够。若零阶已限制于这些有限词，以下推导只需相应数目的磁标签和它们所用的定位、权及内部指标。

## 一阶响应的输入

固定 $1\le j\le m$，记 $A=A_j,\ B=A_{j-1}$，$p:A\to B$ 截断，$\partial:A\to B$ 取系数微分 $d/dt$，$G=K^{j-1}$。下式对常标签写，非恒定标签按乘积律延拓。记 $G_i(X;u,T)$ 为将第 $i$ 个标签换为 $Tu_i$ 的值。右侧的 $u$ 默认降到 $B$。

取 $V\in E\otimes B$，满足 $N_E V=0$ 于 $B$。设
$$
        F_X(z;u)=G(X,z;u,V),\qquad
        J_r(X;u)=\int\prod_i\chi(|z-x_i|/r)\,F_X(z;u)\,dz ,
$$
其中 $\chi$ 光滑，在 $[0,1]$ 上为零，在 $[2,\infty)$ 为一。取 $r=b^{-n}$。以下用 $\operatorname{fp}$ 表 $n\to\infty$ 的常数项，允许在分离配置开集上的分布意义下取。具体可用局部有限展开
$$
          \sum_{\lambda\ge1}\lambda^n P_\lambda(n)+o(1),
          \qquad \operatorname{fp}=P_1(0) ,
$$
$P_\lambda$ 为分布系数多项式。逐个测试比较最大实指数及最高次数给唯一性。这个操作与分布微分和固定光滑函数相乘交换。也可用其它具备这两条性质且保持常数的线性提取法。

需要以下两个等式组，每个矩阵各类标签只取一份，和位置、其余标签及点数无关，$M$ 类的矩阵均为标量。

* 有 $\Gamma_E,\Gamma_M$ 使
  $$
       \partial K^j(X;u)=\operatorname{fp}J_r(X;u)
                              +\sum_i G_i(X;u,\Gamma_i).
                                                                    \tag{3}
  $$
* 写 $w(v)=|v|\chi'(|v|)$。有 $S_E,S_M$ 使
  $$
     \begin{aligned}
       \operatorname{fp}\ r^3\int w(v) F_X(x_i+rv;u)\,dv
                                 &=G_i(X;u,S_i),\\
       \operatorname{fp}\ r^4\int v\,w(v)F_X(x_i+rv;u)\,dv&=0.
     \end{aligned}                                                   \tag{4}
  $$

无需知道 $S_i,\Gamma_i$ 数值。在只保留有限群的设计中，磁标签是内部实平面且变换群含两坐标反射和交换即可使对易矩阵为标量。若磁标签存在额外重数，须另行排除内部旋转。

## 从总倍率确定单点的局部矩阵

取实共形向量场和局部倍率
$$
 Y(x)=a+Rx+\lambda x+|x|^2 c-2(c\cdot x)x,\qquad
 \sigma(x)=\lambda-2c\cdot x,\qquad R^*=-R .
$$
在每阶定义
$$
      \mathcal W_Y K=
      \left(\sum_i Y(x_i)\cdot\nabla_{x_i}+\sum_i\delta_i\sigma(x_i)\right)K
                       -\sum_i\sigma(x_i)K_i(X;u,N_i).
$$
**结论为每阶 $\mathcal W_Y K^j=0$。** 由零阶开始，设对 $G$ 已成立。这个分布方程可沿任何保持配置有限且分离的短时共形流积分。将位置沿流移动，乘局部倍率的 $\delta_i$ 次幂，并以负对数倍率指数作用 $N_i$ 于标签，所得分布的时间导数为零。连续性使等式逐点成立。

故 $F_X(z;u)=O(|z|^{-6})$ 于无穷，估计在分离配置紧集上一致。确实可用有限个固定特殊共形变换的坐标片，其极点远离全部 $x_i$，将无穷远移入有限点并保持与其余点分离。取足够小的向量 $c$，特殊共形流分母是 $1+2s\,c\cdot z+s^2|c|^2|z|^2$。先避开在 $0\le s\le1$ 上碰到极点的射线，终态公式由连续性延拓到射线上终点有限处。$V$ 上没有对数权。于是 $J_r$ 存在，下面的积分分部可先截断到半径 $R_0$，由 $Y=O(R_0^2)$ 使外端误差为 $O(R_0^{-2})$。

因为 $\operatorname{div}Y=3\sigma$ 且 $N_EV=0$，有
$\mathcal W_Y^X F_X(z;u)=-\operatorname{div}_z(Y(z)F_X(z;u))$，左侧只算原有的槽。分部积分后微分都落在截断上。各环分离时，径向导数乘
$$
     \frac{(Y(x_i+rv)-Y(x_i))\cdot v}{r|v|^2}
                        =\sigma(x_i)-r\,c\cdot v .
$$
因此 (4) 给 $\mathcal W_Y\operatorname{fp} J_r=\sum_i\sigma(x_i)G_i(X;u,S_i)$。对 (3) 的局部项作用 $\mathcal W_Y$ 得到 $[N_i,\Gamma_i]$。再把 $\partial$ 穿过 $\mathcal W_Y$，得到
$$
      p\mathcal W_Y K^j=0,\qquad
      \partial\mathcal W_Y K^j
             =\sum_i\sigma(x_i)G_i(X;u,T_i),\qquad
      T_i=S_i+[N_i,\Gamma_i]-\partial N_i .
                                                                    \tag{5}
$$
右侧均用 $B$ 中的矩阵，$\partial N_i$ 从上阶求导。这里完全没有输入 $T_i=0$。

取 $Y(x)=x$，把 (5) 沿普通伸缩 $0\le s\le h$ 积分。上阶被积原函数取为
$$
             e^{s\sum\delta_i}K^j(e^s X;(e^{-sN_i}u_i)_i).
$$
它的两端由 (1) 相等。对其 $s$ 导数取 $\partial$ 时，微分碰到标签的项由 $p\mathcal W_Y K^j=0$ 消失。以 $G$ 的连续倍率律移回 $X$，得
$$
       \sum_i G_i(X;u,\overline T_i)=0,\qquad
       \overline T_i=\int_0^h e^{sN_i}T_i e^{-sN_i}\,ds .
                                                                    \tag{6}
$$
这是**同时**作用于全部标签的零式。只用两枚 $M$ 时，$2\overline T_M$ 乘非零常数项的磁二点为零，故 $\overline T_M=0$。接着只用一枚 $E$ 和一组 $M$，由 (2) 得 $\overline T_E=0$。确实若其某列非零，取最低非零 $t$ 次数，在 (6) 中只剩这一列与零阶磁词的配对，矛盾。$\operatorname{ad}N_i$ 幂零，积分算子是 $h$ 倍恒等加幂零，故 $T_i=0$。由 (5) 和 $(p,\partial)$ 联合单射完成归纳。至此一次局部倍率的校准已经由离散伸缩和磁词完成。

## 一条轴的两点

固定单位向量 $e$，取 $Y(x)=x+|x|^2e-2(e\cdot x)x$。$0,e$ 不动，其 $\sigma$ 分别是 $1,-1$。把已得的流方程在这一对上积分，记 $H(a,d)=K^m(0,e;a,d)$，得
$$
            H(U_E a,d)=H(a,U_E d).
$$
两槽互换及空间平移、旋转使 $H$ 对称。零阶实标量初级态的这一配对正是球反射内积，因为把第二点送到无穷且第一点局部倍率取一时，归一乘子由单位距离确定。若 $E$ 单射，常数项在实切向上正定。

本结论按一元驻定弧给出。若目标是[有限阶配对](../relative/README.md#有限阶的线性方程)，还需对同阶所有弧共用一份基坐标配对，并从弧判据转到解析上盖。对实际 XY，(1)、(3)、(4) 的混合核条件仍需构造。本页没有将真实共形场的零阶反射正性当成非零阶的二点互易。
