# 用另一份噪声估计高斯报告的速度

**研究推导，待复核。** 高斯报告的信号可以是非线性的。改变信号时，下面的平方速度只涉及速度向量在加倍剂量下的预测。即使原信号本身的预测能量没有一致上界，也可据此直接比较联合总变差。

## 噪声拆半

设 $S,E$ 有任意给定的联合律。对有限维实向量 $U_h(S)$ 取报告
$$
              Y_h=\sqrt\lambda U_h(S)+W ,
                 \qquad 0\le h\le1,
$$
$W$ 为独立标准高斯，$\lambda\ge0$。假定每份有限试验中 $U_h$ 及关于 $h$ 的连续导数都有界。$I_h$ 记 $(E,Y_h)$ 关于 $h$ 的 Fisher 信息，令 $Y_h'= \sqrt{2\lambda}U_h(S)+W'$。则
$$
   \boxed{\quad
      I_h\le 2\lambda\,\mathbb E
                   |\mathbb E[\dot U_h\mid E,Y_h']|^2,\qquad
      \|\mathcal L(E,Y_1)-\mathcal L(E,Y_0)\|_{\rm TV}
                          \le \tfrac12\int_0^1\sqrt{I_h}\,dh .
   \quad}                                                          \tag{1}
$$
用另两份独立标准高斯 $W',W''$，写 $Y_h=(Y_h'+W'')/\sqrt2$。在参数 $h$ 处取导时，把 $Y_h'$ 固定于这个参数值，邻近信号的变化全部加到第二份噪声上。对任一有界测试 $F$，高斯平移给
$$
       \partial_h\mathbb E F(E,Y_h)
          =\sqrt{2\lambda}\,\mathbb E[F(E,Y_h)W''\cdot\dot U_h(S)].
$$
先条件于 $E,Y_h',W''$，速度改为给定 $E,Y_h'$ 的预测。再条件于 $E,Y_h$ 就得到得分本身。条件 Jensen 及 $W''$ 的独立性给第一式，积分得第二式。

## 热浴替换

以下采用[两侧资料](alias.md#报告和附加记录)的 $H,E,S,\lambda,\delta$ 和 $q\le6/5$。将 $H$ 扩至含有全部邻点的固定步加厚区域 $H_*$，$S_*$ 为对应的真自旋，要求 $I(E:S_*)\le C R^{1-\delta}$。在两端有正比例间隙时，仍只须使用[次线性曲率](../intersect/stiff.md)。对单点有界函数 $F_i$ 记
$$
   \check F_i=\int F_i(\theta)p_i(\theta)\,\frac{d\theta}{2\pi},
       \quad
   p_i(\theta)=
     \frac{\exp(\beta_\chi e(\theta)\cdot\sum_{j\sim i}s_j)}
          {I_0(\beta_\chi|\sum_{j\sim i}s_j|)} ,
          \qquad e(\theta)=(\cos\theta,\sin\theta).
$$
任意资料 $Z$ 及模至多一的 $F_i$ 满足
$$
       \sum_{i\in H}
          \mathbb E|\mathbb E[F_i(s_i)-\check F_i\mid Z]|^2
                         \le C I(Z:S_*).                           \tag{2}
$$
确实对偶点先给其余全部真自旋，则这些点的中心化残差独立且有界。任意实权 $v_i$ 的和有 $C\sum v_i^2$ 的次高斯二次型上界。奇点同理，两组用 Cauchy 合并，再用熵变分即可。

允许[报告的条件熵界](alias.md#报告和附加记录)作如下推广。给定 $S_*$ 后各报告独立且与 $E$ 条件独立，可同时使用本点及其邻点。对任意先验 $\pi$ 定义在 $S_*$ 上，要求每点
$$
      D(\mathcal L_\pi(Y_i)\Vert\nu_i)\le
        C\left(\lambda^2+\lambda\sum_{j\le J}|\pi T_{ij}|^2\right),
           \qquad J\le \log^C(2R),
$$
$T_{ij}$ 是一致有界、Haar 均值零的单点函数、其热浴平均或二者的有界线性组合。则[预测界 (4)](alias.md#报告和附加记录)同时适用于本点和热浴平均。确实对[初始预测 (6)](alias.md#任意有界函数的初始预测)先在全真自旋上估计本点函数，再用 (2)。给定 $S_*$ 后 $I(S_*:Y)\le C J N\lambda$，于是[虚拟高斯 (9)–(11)](alias.md#给每个高次谐波另读一份块差)中只有对数幂损失。最末用 (2) 付出 $C\lambda(R^{1-\delta}+JN\lambda)$，是严格负幂。四次方误差也可用 (2)，因为函数一致有界。

## 报告的线性部分

若 $U$ 的第 $i$ 块在实 Hilbert 空间 $V_i$ 中，是一个一致有界的单点向量函数或其热浴平均，Haar 均值零且二次谐波为零，令 $A_i s_i$ 表原单点函数的一次谐波部分。允许两种型式的和，$\dim V_i\le \log^C(2R)$。则
$$
  \boxed{\quad
      \|\mathcal L(E,\sqrt\lambda U+W)
                 -\mathcal L(E,\sqrt\lambda (A_i s_i)_i+W)\|_{\rm TV}
                                    \le C R^{-\eta}
      \quad}                                                        \tag{3}
$$
对充分小的 $\xi,\eta>0$ 成立。若 $D_2(2-q+\delta)>q$，可允许二次谐波。取两信号的直线插值，将 (1) 用于任一固定正交坐标系中的全部分量。每点高斯报告满足上节的熵界。速度是去掉一次谐波后的函数、其热浴平均及一次谐波的热浴残差之和，故预测平方可用上节的界，得 (3)。这里保留的是两侧真实资料的联合总变差估计。

## 交错颜色改回双分量

在 $H$ 的偶点取第一坐标，奇点取第二坐标，记所取指标为 $j(i)$。只在该坐标读 $\sqrt{2\lambda}s_i^{j(i)}+W_i$。可用辅助纯噪声及正交变换把这个报告和双分量的 $\sqrt\lambda S+W$ 放在共同空间，并保留 $E$，其联合律总变差相差 $O(R^{-\eta})$。这一步只须 $\lambda(R^{1-\delta}+N\lambda)$ 是 $R$ 的严格负幂。

具体地，在各长方体内沿相邻格点的蛇形次序两两成对，壳可分成固定数个长方体，每块至多留一处。对一对相邻偶奇点 $x,y$，把偶点读数与一枚纯噪声正交合成均值都是 $\sqrt\lambda s_x^1$ 的两枚单位噪声读数。奇点同理，均值取 $\sqrt\lambda s_y^2$。两份噪声可逆还原，附加噪声独立。未配对点也用纯噪声补够两个分量，其信号差的平方和只为常数。

现在与逐点双分量信号作直线插值。每处速度是相邻差或零。给定任意 $Z$，有
$$
       \sum_{xy\ \mathrm{成对}}
          \mathbb E|\mathbb E[s_x-s_y\mid Z]|^2
                         \le C I(Z:S) .
$$
确实任意权的线性组合对应一组不交边流的散度，故由[红外高斯支配](../../continuity/ergodic.md#一任何平移不变态的高斯支配)有单位量级的次高斯二次型上界。取 $Z=(E,Y_h')$，其信息至多 $I(E:S)+C N\lambda$。代入 (1) 即得结论。
