# 给定整套交错真号后的有噪自旋近似

三维最近邻零场自由 XY 取 $\beta_\chi$，$R$ 为[交错真号](binary.md)。这里允许在保留 $R$ 的同时比较两种**完整逐点高斯观测**，无需真实两端的信息上界。使用[半圆条件模型的局部证书](../../embedding/association/bit.md#把两点最大相关压为一个单点算子)。以下为研究推导，待复核。

## 结论

设 $H$ 为 $N$ 个格点，$S=(s_i)_{i\in H}$，读
$$
                    Y_\lambda=\sqrt\lambda S+W
$$
其中 $W$ 为独立标准二维高斯表。先给定全格 $R$。也允许在任意有限区域中给定区域内全部 $R$ 及外部全部原角，$H$ 取在该区域内。记此先验的条件均值、协方差为 $m,C$。对每一份固定交错号和每种外边界，一致地
$$
 \boxed{\qquad
       D\left(\mathcal L(Y_\lambda\mid\text{已给资料})\ \middle\|\
                      \mathcal N(\sqrt\lambda m,I+\lambda C)\right)
                                            \le C_{\rm abs} N\lambda^3,
                 \qquad 0\le\lambda\le c/\log(2N).
       \qquad}                                                      \tag{1}
$$
若将右边高斯的协方差只取 $I$，则相对熵上界为 $C_{\rm abs}N\lambda^2$。符号 $C_{\rm abs}$ 为常数，$C$ 为条件矩阵。

取 $H\subset Q_{C_1 L}$，$N\asymp L^3$。存在显式的局部函数 $m_i^*(R)$、$C_{ij}^*(R)$，只读距 $i$ 至多 $K\log(2L)$ 处的交错号，后者在 $|i-j|_\infty>K\log(2L)$ 时为零。令
$$
           T=\sqrt\lambda\,m^*(R)+(I+\tfrac12\lambda C^*(R))W .
$$
对任意 $A>0$，$K$ 充分大时，若 $E$ 是上述 $K\log(2L)$ 邻域外的任意真角记录，则
$$
    \boxed{\quad
     \|\mathcal L(E,R,Y_\lambda)-\mathcal L(E,R,T)\|_{\rm TV}
                         \le C_A\big(\sqrt{N\lambda^3}+L^{-A}\big).
        \quad}                                                      \tag{2}
$$
由[全尺度易感率下界](../../os/reflection.md#所有尺度的幂次)，取 $\lambda=t/X_L$，$1\le t\le L^{1/3-\epsilon}$ 时右端按幂消失，无需全格距收敛。若只用
$$
                         T_0=\sqrt\lambda\,m^*(R)+W ,
$$
(2) 中第一项改为 $\sqrt{N\lambda^2}$，因而在[任意非高斯实现列](../kelvin/tree.md)上仍允许 $1\le t\le L^\xi$，某个 $\xi>0$。这两式均可以在 $E,R$ 的每份固定取值下作条件比较，采取相应的 Gibbs 版本。

## 交错号下的小外场

先在有限区域给足外部原角和内部交错号。无其它场时，[条件协方差 (6)](../../embedding/association/bit.md#从单边估计到任意边界)来自每条边两点最大相关至多 $0.166$。若每个点再加模不超过固定 $d_0>0$ 的实外场，仍可用同一个上界。事实上证书中的 $b=13/25$ 严格大于 $\beta_\chi$，取 $d_0<5(b-\beta_\chi)$，任一边两端的其余邻场加本点外场模仍至多 $5b$。因此两点比较及半群证明逐字适用。

记 $U_{ijk}$ 为该小场下任意三枚分量的中心三阶矩，$i,j,k$ 允许重合。若三点直径为 $r$，至少有一个点距其余二者都不小于 $r/2$。把该点的中心化分量和另两枚中心化分量的积作协方差。由于这两个函数的单点变化有固定上界，条件协方差估计给
$$
         |U_{ijk}|\le C_2 e^{-c_2 r},\qquad
                \|U\|_{\rm HS}^2\le C_3 N .                         \tag{3}
$$
同样得到 $C$ 的各行绝对和有统一上界。给全格报告时可在有限区域内先固定外角再送区域增大。边界影响按同一协方差界指数消失，给任意整张报告和额外小场一致的极限。

## 条件协方差的变化

以下期望均在最初给定资料的条件律里计算。用独立布朗运动 $B_s$ 读 $Z_s=sS+B_s$，$0<s\le\lambda$。$Z_s/\sqrt s$ 与精度 $s$ 的报告同分布，布朗桥无额外信息。因每个 $|s_i|=1$，当前后验只是加单点场 $Z_s(i)$。记 $m_s,C_s,U_s$ 为该后验的均值、协方差及中心三阶张量，$m_0=m,C_0=C$。由指数混合的 Itô 公式，在真实创新布朗运动 $\widetilde B_s$ 下
$$
          dm_s=C_s\,d\widetilde B_s,\qquad
                  d C_s= U_s[d\widetilde B_s]-C_s^2\,ds .            \tag{4}
$$
这里第二式先对未中心化二阶矩作条件均值鞅微分，再减去 $m_sm_s^{\mathsf T}$，三阶张量沿最后一槽收缩。有限格上信号有界，所有二阶积分均存在。

$0<s\le c/\log(2N)$ 时，任一场超过 $d_0$ 的概率至多 $C N e^{-c'/s}$，由高斯尾和并界。该例外只用 $\|U_s\|_{\rm HS}^2\le C N^3$，其余用 (3)。故取 $c$ 足够小有
$$
                       \mathbb E\|U_s\|_{\rm HS}^2\le C' N .
$$
令 $V_s=C(I+sC)^{-1}$，即同初始均值和协方差的高斯先验的后验协方差。因 $V'_s=-V_s^2$，由 (4)
$$
 \begin{aligned}
  \partial_s\mathbb E\|C_s-V_s\|_{\rm HS}^2
      &=\mathbb E\|U_s\|_{\rm HS}^2
          -2\mathbb E\operatorname{Tr}[(C_s-V_s)(C_s^2-V_s^2)]\\
      &\le C' N .
 \end{aligned}
$$
被减去的迹正是 $\operatorname{Tr}[(C_s-V_s)^2(C_s+V_s)]\ge0$。另一方面
$$
       V_s-\mathbb E C_s\succeq0
$$
因为给定原信号先验时，最佳仿射估计误差矩阵为 $V_s$，而条件均值允许所有估计。将迹差求导，得
$$
 \begin{aligned}
    \partial_s\operatorname{Tr}(V_s-\mathbb E C_s)
      &=\mathbb E\|C_s-V_s\|_{\rm HS}^2
                          -2\operatorname{Tr}[V_s(V_s-\mathbb E C_s)]\\
      &\le C' N s .
 \end{aligned}                                                      \tag{5}
$$

## 熵与局部化

记 (1) 左端为 $D(s)$，把 $\lambda$ 换为 $s$。它等于真实报告及匹配高斯报告分别对纯噪声的相对熵之差，因为高斯与纯噪声的对数密度比是二次多项式，两种报告的一二阶矩相同。由[报告相对熵导数](../entropy/posterior.md#两类观测)与高斯公式，
$$
                   D'(s)=\tfrac12\operatorname{Tr}(V_s-\mathbb E C_s).
$$
结合 (5) 的零初值再积分得 (1)。若只匹配均值，增加量是
$$
       \tfrac12\big(\lambda\operatorname{Tr}C-\log\det(I+\lambda C)\big)
                                     \le C' N\lambda^2,
$$
这里用 $C$ 的统一行和上界。

最后对 $H$ 外围补足宽度 $K\log(2L)$ 的交错号，再把更远的所有外角固定。将 $m_i$ 换为以 $i$ 为中心半径 $K\log(2L)/2$ 盒内读交错号、外部取自由边界时的预测 $m_i^*$。将 $C_{ij}$ 在 $|i-j|_\infty\le K\log(2L)/4$ 上换为这个盒内的条件协方差，其余置零，再对称化得 $C^*$。由两点指数界与边界影响估计，
$$
    \max_i |m_i-m_i^*|+\max_i\sum_j|C_{ij}-C_{ij}^*|
                                \le C' e^{-c' K\log(2L)}.
$$
对称化后仍只读距 $i$ 至多 $K\log(2L)$ 的交错号。

将匹配高斯的协方差换为 $(I+\lambda C^*/2)^2$，差的 Hilbert–Schmidt 范数至多 $C'\sqrt N(\lambda^2+\lambda L^{-c'K})$。两者谱均在固定正区间，故高斯相对熵公式及 Pinsker 给相同量级的总变差上界。均值的改动再付 $C'\sqrt{N\lambda}L^{-c'K}$。取 $K$ 足够大，与 (1) 合并得 (2)。由于代价对区域外固定的每种角表一致，最后对外角按任一实际条件律平均即可。

这里额外保留 $R$ 是为了加强联合律的比较，应用到屏蔽时并不要求实际报告者再给出 $R$。$T$ 的噪声只在对数半径内耦合，$T_0$ 的噪声逐点独立。两者的信号都是本地的二值表函数，但回答本身仍为连续高斯向量。
