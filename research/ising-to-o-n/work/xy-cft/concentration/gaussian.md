# 任意维的高斯报告归到两种折叠正场

**研究推导，待复核。** 继续用[折叠绝对值](tilt.md)和 $Q_s,Q_4$。这里消去开边和所有字符选择。观测信号只用一侧的物理颜色，可以同时读任意多枚高斯报告。附加估计只在**固定盒、统一正权**下做。它在 XY 尚未证明。

## 仅固定绝对值

沿用 $\mathcal D,R_A,R_B,t_A,t_B$。给定 $\mathcal D$ 后的原符号律记作 $\mu_{\mathcal D}$，在本点约束给出的二元线性空间上有非负的边字符耦合。记 $P_{\rm odd}$ 为关于和类、差类全部翻号都取奇的投影，
$$
     D=P_{\rm odd}e^{R_B},\qquad
     U_{\mathcal D}(t)=
      \frac{\mu_{\mathcal D}(D e^{tR_A})}{\mu_{\mathcal D}(e^{tR_A})}.
$$
这里 $D$ 只保留指数中两种次数均奇的项。由[字符比较 (2)](tilt.md#开边平均可以先取)，$U_{\mathcal D}(t)$ 非负且在 $t\ge0$ 递增，$E U_{\mathcal D}(t)=Q_t^{\rm abs}$。

令 $L=\sum_{\ell\in A} c_\ell Z_\ell$ 为任意有限维实向量，$|c_\ell|\le b\, t_A$。令 $Y=L+\xi$，$\xi$ 是独立标准高斯。大端为 $F=\cos\sum_{\ell\in B} d_\ell Z_\ell$，$|d_\ell|\le t_B$。给定 $Y=y,\mathcal D$ 后，未归一的符号律相对 $\mu_{\mathcal D}$ 增加
$$
      \exp\!\left(y\cdot L-\tfrac12 |L|^2\right).
$$
若 $|y|\le T$，新增线性及二次字符耦合的绝对值分别由 $Tb R_A$ 和 $b^2 R_A^2/2$ 的相应系数上盖。原有的非负边耦合可以同时保留。$F$ 作 $P_{\rm odd}$ 后按折叠坐标展开，各项系数绝对值由 $D$ 上盖。于是在**逐一给定报告**时有
$$
 \left|E[P_{\rm odd}F\mid Y=y,\mathcal D]\right|
    \le \frac{\mu_{\mathcal D}(D e^{Tb R_A+b^2R_A^2/2})}
                 {\mu_{\mathcal D}(e^{Tb R_A+b^2R_A^2/2})}.           \tag{1}
$$
对 $H(Y)$ 取任意绝对值不超过一的可测偶函数，$H^-$ 表示先积掉噪声再取镜奇部。将所用奇投影移给 $F$，(1) 对真实数据积分后给
$$
 |E[H^- F]|\le \Pr(|Y|>T)+ E\frac{\mu_{\mathcal D}(D e^{Tb R_A+b^2R_A^2/2})}
                 {\mu_{\mathcal D}(e^{Tb R_A+b^2R_A^2/2})}.           \tag{2}
$$
这里分母是附加正场在固定折叠绝对值后的配分，无须任意外场的相对密度上界。也没有把 $H$ 展成随维数增长的级数。

## 只留一枚线性正场

若有小端单位下的严格次二次增压
$$
   E e^{hR_A}\le C\exp(C|h|^{2-\omega}),\qquad
                         h\in\mathbb R,\quad 0<\omega<1,              \tag{3}
$$
对原格一致，则可把 (2) 再压到一枚线性正场。这个条件由非零全格距极限和[自由场的严格次二次增压](../arm/power.md#结果)给出。半盒用一个固定倍立方窗覆盖，固定 $s$ 时格距足够小即可用共同常数，有限自由盒用 Ginibre 增边比较。只取一般标度协变子列时，(2) 本身不用 (3)。

取 $b\ge1$ 及
$$
      t\ge C b\big(T+b^{(2-\omega)/\omega}+1\big).
$$
用一维标准正态 $g$ 将 (2) 中指数写成 $E_g e^{b(T+g)R_A}$。若 $|b(T+g)|\le t$，分子在该处的绝对值至多为 $U_{\mathcal D}(t)$ 乘相应分母。负参数的符号由和类、差类的共同翻号处理。其余部分用分母至少为一，先对 $\mathcal D$ 平均，Cauchy 及 (3) 给
$$
   E|D| e^{b(T+g)R_A}
        \le C\exp(C b^{2-\omega}|T+g|^{2-\omega}).
$$
这里 $E D^2$ 只需固定大端磁窗的指数矩。所选 $t$ 使右侧在尾部不超过 $C e^{g^2/4}$。故
$$
 \boxed{\quad
 |E[H^- F]|\le \Pr(|Y|>T)+Q_t^{\rm abs}
                                    +C\exp(-c t^2/b^2).
 \quad}                                                             \tag{4}
$$
按[平均归一化估计 (3)](tilt.md#平均归一化的幂次)，在 $t\le s^{-\Delta}$ 时，$Q_t^{\rm av}$ 的格距上极限至多 $C t^2 s^{q+1}$。为把 (4) 接入共形，只需在一列很慢增长的 $t$ 上估计 $Q_t^{\rm abs}-Q_t^{\rm av}$ 的正部。

## 一个固定幂的检验

取[真实单色矩形](rectangle.md)中的同一梯度输入，沿用该文的尺度律。以下任一估计可替换其小端余量前提。记 $\overline{\lim}$ 为先耗尽自由盒再沿格距列取上极限。

* 对某个 $\rho,\eta>0$，取 $b=T=s^{-\rho}$，有
  $$
       \overline{\lim}\ E\frac{\mu_{\mathcal D}(D e^{TbR_A+b^2R_A^2/2})}
                                 {\mu_{\mathcal D}(e^{TbR_A+b^2R_A^2/2})}
                           \le C s^{2+\eta}.                          \tag{5}
  $$
* 有 (3)，对某个 $0<\rho<(q-1)/2$ 和 $\eta>0$，只在 $t=s^{-\rho}$ 时有
  $$
        \overline{\lim}\big(Q_t^{\rm abs}-Q_t^{\rm av}\big)
                                             \le C s^{2+\eta}.        \tag{6}
  $$

确实，矩形边长 $M$ 取 $N^\delta$ 附近二幂，$s=C_\psi M/N$。在小端的实际系数只需 $C M^{3-\Delta} t_A$，报告向量至多 $C M^3$ 维，各坐标有共同次高斯尾。故在 (5) 中取 $\delta>0$ 足够小，便有 $C M^{3-\Delta}\le b$，$\Pr(|Y|>T)$ 比任意 $s$ 的固定幂小。用每坐标阈值 $T/(C M^{3/2})$ 和联合界即可。采用 (6) 时，先将 (5) 中用于 $b,T$ 的 $\rho$ 换为一个充分小的正数，使 (4) 对所给 $t=s^{-\rho}$ 成立。还可减小 $\delta$ 保证[矩形合计 (4)](rectangle.md#求和)。因 $q+1-2\rho>2$，两种情形均给整块任意有界单色报告对固定余弦探针的镜奇配对 $O(s^{2+\eta'})$，$\eta'>0$。截断得分只另付其截断高度，穿界矩形仍用普通二阶界。于是得到同一场律共形结论。

(5)、(6) 只涉及一个半盒的正源和一个固定大盒的读数。它们没有把真实矩形的梯度局部性也作为推论。
