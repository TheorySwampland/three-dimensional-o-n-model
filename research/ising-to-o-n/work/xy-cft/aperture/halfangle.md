# 半角的正概率模型与曲率差

**有限图推导，待复核。** 将[双角展开](discriminant.md)换成真实高斯变量，使每张条件角表都有正密度。相位曲率的亏损恰为这份概率律的 Fisher 信息。中性差则是一枚条件正弦的二阶矩，或一条测试边的观测方差差。

## 合成概率

在有限维角环面上，$d_e$ 为整数行，$J_e\ge0$，$A$ 为实边相位。置
$$
     Z_A=\int \exp\Big(\sum_e J_e\cos(d_e\theta+A_e)\Big)d\theta,\qquad
     C_A(p)=E_A e^{\mathrm i p\theta},
$$
其中角积分用积 Haar 概率。固定端角可在 $A$ 中处理。对另一份 Haar 角 $\varphi$ 及与边数同维的标准高斯 $\gamma$，写
$$
     h_A(\varphi)_e=\sqrt{2J_e}\cos(d_e\varphi+A_e/2),\qquad
     L_A(y)=\int e^{y\cdot h_A-\|h_A\|^2/2}\,d\varphi .
$$
给定 $y$ 后以被积式除以 $L_A(y)$ 为 $\varphi$ 的条件密度，记该条件期望为 $\nu_{A,y}$。取
$$
          dQ_A(y)=\frac{L_A(y)^2}{Z_0 Z_A}\,d\gamma(y).
$$
此处使用**平方**。若直接按普通高斯报告的边缘 $L_A\,d\gamma$ 抽样，以下等式一般不同。

确实
$$
  \int L_A L_B\,d\gamma=Z_{(A+B)/2} Z_{(A-B)/2}.                    \tag{1}
$$
先积分高斯，得到指数 $h_A(\varphi)\cdot h_B(\psi)$，再按积化和差，取 $\theta^+=\varphi-\psi,\ \theta^\xi=\varphi+\psi$，得到右侧。该满射把积 Haar 仍推到积 Haar。特别 $Q_A$ 为概率。
