# 三个条件磁矩与同图的高斯观测

**有限图推导，待复核。** 取任意零场自由铁磁 XY 图，允许平行边、接线和删边。下文把两份角产生的复高斯观测改写为单张 XY 各个键的真实高斯观测。两模型中的期望分别记出。尚未证明一般图上的协方差符号。

## 两种实验

定向每条边，写 $z_e(\theta)=\exp(\mathrm i(\theta_i-\theta_j))$，$\chi_P(\theta)=\exp(\mathrm i\sum_x P_x\theta_x)$，$P$ 为整数荷表。固定边集 $D$。置
$$
 \begin{aligned}
     a_e&=\sqrt{J_e/2},\qquad
     H_w(\theta)=2\sum_{e\in D} a_e\operatorname{Re}
                                      (\bar w_e z_e(\theta)),\\
     Z(w)&=\int e^{H_w(\theta)}d\theta,\qquad
     m_P(w)=\frac{1}{Z(w)}\int\chi_P(\theta)e^{H_w(\theta)}d\theta ,
 \end{aligned}
$$
角积分总用 Haar 概率。$\gamma(dw)$ 为独立标准复高斯，即单点平面密度 $\pi^{-1}e^{-|w|^2}$。用 $C_D(P)$ 表仅保留 $D$ 的真实零场 XY 归一荷矩，$Z_D^{\rm XY}$ 表其配分。记 $L_D=e^{\sum_{e\in D}J_e}Z_D^{\rm XY}$。

* 双角实验先取 $\alpha,\beta$，使 $\alpha-\beta$ 服从 $D$ 上真实零场 XY 律，$\beta$ 独立 Haar。再观测
$$
             W_e=a_e[z_e(\alpha)+z_e(\beta)]+\xi_e,\qquad e\in D ,
$$
$\xi\sim\gamma$ 独立。$W$ 的边缘律为 $d\rho=Z(w)^2d\gamma(w)/L_D$。给定 $W=w$，$\alpha,\beta$ 独立同律，各自密度为 $e^{H_w}/Z(w)$。

* 单角实验取 $\theta$ 为 $D$ 上真实零场 XY，再在各边独立观测
$$
             Y_e=a_e z_e(\theta)+\xi_e,\qquad
             W_e^0=Y_e+a_e .
$$
此时 $d\rho_0(w)=Z(w)e^{H_w(0)}d\gamma(w)/L_D$ 为 $W^0$ 的律。给定 $W^0=w$，$\theta$ 的密度仍为 $e^{H_w}/Z(w)$。

两式都由完成平方得到。双角实验中 $\sum_e|a_e(z_e(\alpha)+z_e(\beta))|^2$ 恰为 $\sum_e J_e$ 加上 $\alpha-\beta$ 的相互作用指数，消去先验后两份后验就分开。单角实验将 $\beta$ 固定为零，同样消去相互作用。于是
$$
             E_\rho |m_P|^2=C_D(P)=E_{\rho_0} m_P .
                                                                    \tag{1}
$$

## 三个磁矩

记 $X$ 为另一整数荷表。直接有
$$
  \boxed{\quad E_\rho [m_X m_P\overline{m_{X+P}}]
                          = E_{\rho_0}[m_X m_P].\quad}               \tag{2}
$$
确实在双角实验用 $\overline{\chi_{X+P}(\beta)}$ 代替最后一个条件矩，改变量 $w'_e=w_e\overline{z_e(\beta)}$。旋转不改复高斯噪声的律，故 $W'$ 恰为单角实验的 $W^0$。由 $m_Q(w)=\chi_Q(\beta)m_Q(w')$，三个角因子相消即得。两边都实，由共轭对称可见。

对 $P,-P$ 平均，得到
$$
 \begin{aligned}
 B_D(X,P)
  &:=\tfrac12 E_\rho\!\left[
         m_Xm_P\overline{m_{X+P}}
              +m_X\bar m_P\overline{m_{X-P}}\right]\\
  &=C_D(X) C_D(P)+
      \operatorname{Cov}\!\left(
        E[\operatorname{Re}\chi_X(\theta)\mid Y],
        E[\operatorname{Re}\chi_P(\theta)\mid Y]\right).
 \end{aligned}                                                       \tag{3}
$$
第二行协方差完全在单角实验中。即使没有整流格，这个计算也在原图的物理键上精确成立。[半圈检验 (4)](parity.md#一个高斯后验中的两个余弦)中相应的先验为一份离散高斯。

## 只保留局部观测

设 $D\subset E$，按全图 $E$ 取双角先验，只给出 $D$ 上的 $W$。令
$$
       b_X(W)=E_E[\chi_X(\alpha)\mid W|_D].
$$
在全图先公开全部观测再条件平均到 $D$ 也给同一读数。对少观测的边展开
$$
     \exp\!\left(\sum_{e\in E\setminus D}J_e\operatorname{Re}
                                              z_e(\alpha-\beta)\right)
         =\sum_P c_P\,\chi_P(\alpha)\overline{\chi_P(\beta)},
                 \qquad c_P=c_{-P}\ge0 .
$$
系数总和有限，由逐边 Bessel 展开即得。$D$ 图中多余的孤立点仍取独立角。此时局部观测的边缘与 $b_X$ 为
$$
       d\rho_{E,D}(w)
          =\frac{\sum_P c_P |m_P(w)|^2}{\sum_P c_P C_D(P)}d\rho(w),
       \quad
       b_X(w)=
           \frac{\sum_P c_P m_{X+P}(w)\bar m_P(w)}
                {\sum_P c_P |m_P(w)|^2}.
$$
这里的 $m$ 始终只在 $D$ 计算，$c_0>0$。取内积并用 (2)–(3)，
$$
     \boxed{\quad
       E_{E,D}[b_X\bar m_X]
                =\frac{\sum_P c_P B_D(X,P)}{\sum_P c_P C_D(P)} .
             \quad}                                                 \tag{4}
$$
因此若 (3) 的协方差非负，就有
$$
                 E_{E,D}|b_X|^2\ge C_D(X)^2,                        \tag{5}
$$
因为 $|m_X|\le1$。事实上若 $C_D(X)\ge c>0$，只须 (4) 在该范围有某个固定正下界，就能得到相应的投影下界。没有把 $E_{E,D}|m_X|^2$ 直接按 (1) 代换，(1) 的第一项所用律为 $\rho$。

## 一个可以直接验证的情形

若 $D$ 为森林，则 (3) 协方差非负。允许先把同一对顶点上的平行边合并，因在单角实验中同一对端点的若干高斯观测只须取沿信号向量的单位投影，其余为独立噪声。若某个荷表在某一分量总荷非零，对应条件均值恒零。以下只算每个分量总荷为零的表。

森林的边角 $\phi_e=\theta_i-\theta_j$ 独立，先验密度正比于 $e^{J_e\cos\phi_e}$。任一中性字符都可写成 $\exp(\mathrm i\sum_e n_e\phi_e)$。在单角实验记 $W_e^0=r_e e^{\mathrm i\psi_e}$，$t_e=2a_e r_e$。给定半径，$\psi_e$ 独立且密度正比于 $e^{t_e\cos\psi_e}$，因为 $Z(w)=\prod_e I_0(t_e)$。整数表 $n$ 的条件余弦为
$$
              \prod_e \frac{I_{|n_e|}(t_e)}{I_0(t_e)}
                             \cos\!\left(\sum_e n_e\psi_e\right).
$$
给定半径时这些条件余弦之间的协方差由 Ginibre 非负。再对所给角平均，每个条件余弦的均值变成 $\prod_e [I_{|n_e|}(t_e)/I_0(t_e)]^2$，是各自半径递增的函数。递增性只需在一枚单角上用 Ginibre，将场强微分。半径彼此独立，所以再平均时的协方差也非负。

有圈时给定半径后 $Z(w)$ 仍依赖各圈上的相位，单个 $m_P$ 也有同一配分作分母。上述逐边计算不再适用。一般图的 (3) 符号仍待证明。
