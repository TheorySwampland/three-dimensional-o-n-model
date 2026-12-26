# 两层相位预测与分别观察的高斯实验

**研究推导，待复核。** 对[四平面定心](../centerstep/move.md)中用到的相位平方，下面给一个只涉及两张**普通单层图**的上界。每张图用独立的高斯观察。倾斜的两层在给定原记录时可以有任意依赖，条件交叉协方差的平方由两次精度积分及原熵控制。仍缺单层预测乘积的幂次，不能直接把测量后的两张输出改成普通独立律。

## 固定图

原记录为 $\mathcal R$，给定记录后两层在普通律 $\mu$ 下独立。令各层的向量表为 $A,B$，每点 $i$ 有 $A_i,B_i\in\mathbb R^2$，长度均为一，例如[边上角词](branch.md#资料与结论)在每层各自的单位复相位。每个所测词只要求能写成两层各一枚单位相位的积，层内允许依赖该层的多个位置。表可重复，长度至多为 $C n$。设 $\nu$ 为任意联合律，
$D_{\rm KL}(\nu\Vert\mu)\le nd$，记
$$
       p_i=\mathbb E_\nu[A_i\otimes B_i\mid\mathcal R].
$$
给真实信号加两份独立的标准向量布朗运动
$$
          Y_s=sA+W_s,\qquad Z_v=vB+W'_v .
$$
把观察看成实向量表。对任意给定 $\mathcal R$，在普通角律中作两个**分开的**预测
$$
     a_i(s,y)=\mathbb E_\mu[A_i\mid \mathcal R,Y_s=y],\qquad
     b_i(v,z)=\mathbb E_\mu[B_i\mid \mathcal R,Z_v=z] .
$$
对 $0<\tau,\sigma\le1$ 有
$$
 \boxed{\quad
   \frac1n\sum_i\mathbb E_\nu\|p_i\|_{\rm HS}^2
     \le \frac{C d}{\tau\sigma}
       +\frac{C}{n\tau\sigma}\int_\tau^{2\tau}\int_\sigma^{2\sigma}
         \mathbb E_\nu\sum_i |a_i(s,Y_s)|^2 |b_i(v,Z_v)|^2\,dv\,ds .
      \quad}                                                        \tag{1}
$$
最后的期望在 $\nu$ 的信号上抽两份真实独立噪声。若只测标量符号，同样成立。

给定记录后用 $\nu$ 作全部后验，写 $\hat A,\hat B$ 为同时给定两个观察后的均值，$K_{s,v}$ 为 $A,B$ 的条件交叉协方差矩阵。令
$$
      \mathcal I(s,v)=I_\nu(Y_s;Z_v\mid\mathcal R).
$$
数据处理及普通条件独立性给
$\mathcal I(s,v)\le I_\nu(A;B\mid\mathcal R)\le nd$。而且
$$
        \partial_s\partial_v \mathcal I(s,v)
                     =\tfrac12\mathbb E_\nu\|K_{s,v}\|_{\rm HS}^2 .  \tag{2}
$$
为说明这一步，对任一有界信号 $X$ 用高斯观察 $tX+W_t$，完整过去与末时刻给出同一后验。给任一有界读数 $U$ 作预测，预测鞅的微分等于
$\operatorname{Cov}(U,X\mid\text{观察})$ 乘创新微分
$dY_t-\mathbb E(X\mid\text{观察})dt$，这是对似然 $e^{Y_t\cdot X-t|X|^2/2}$ 直接作 Itô 商法则。均方的时间导数因而是相应协方差的平方和。对同一观察的两种先验，输出对数密度比的期望导数等于两种预测之差的平方均值的一半。确实两种混合似然取对数后各自给
$\hat X\cdot dY_t-|\hat X|^2dt/2$，在第一种先验下相减取均值即得。两式均可带任意固定的先验资料。

把第一份先验取为已给 $Z_v$ 的 $A$ 律，第二份取为未给的律，两者都先给定 $\mathcal R$。对 $Y_s$ 的密度比求导，再用塔式，
$$
     \partial_s\mathcal I(s,v)
       =\tfrac12\left[\mathbb E_\nu|\hat A|^2
               -\mathbb E_\nu|\mathbb E_\nu(A\mid\mathcal R,Y_s)|^2\right].
$$
按 $v$ 对第一项用预测平方公式，第二项不变，得到 (2)。于是正矩形上的交叉协方差平方积分至多 $2nd$。

比较 $\nu$ 与 $\mu$ 在同时保留记录、$Y_s,Z_v$ 后的相对熵，仍至多 $nd$。固定 $v$ 并按 $s$ 用密度比公式，普通条件预测只读 $Y_s$，故
$$
              \int_\tau^{2\tau}
                      \mathbb E_\nu|\hat A-a(s,Y_s)|^2\,ds\le2nd .
$$
另一层交换方向也成立。最后 $p_i$ 等于在 $\mathcal R$ 下对
$\hat A_i\otimes\hat B_i+(K_{s,v})_{ii}$ 取条件均值。保留对角块的平方和不超过整个矩阵的平方和，预测模长都至多一。用 Jensen 和以上三式证明 (1)。

## 用于平方指数

对[角词的平方](branch.md#资料与结论)，$d=Ct^2$。取 $\tau=\sigma=t^\lambda$。如果 (1) 右侧第二项在真实倾斜下至多 $C\tau^{1+\epsilon}$，其中 $\epsilon>0$ 固定，则取
$\lambda=2/(3+\epsilon)$，平方费用的幂就可取
$$
                       \frac{2+2\epsilon}{3+\epsilon}>\frac23.
$$
此处只说未除模长的预测。该幂会越过[定心迭代](../centerstep/move.md#全部平面)中三张平面所要求的界，仍须处理模长倒数与小模长损失。对数信息积分本身在 $2/3$ 的等号处已没有余量。

## 普通符号层的谱上界

在原始两平面的相位差实验，可以额外读取两平面内每个实坐标的绝对值，再用两对单轴符号乘积恢复相位差，系数绝对值至多一。普通条件律下每层是零场 Ising。下面只在**一份固定的普通条件律**下取信号与观察。记符号协方差矩阵为 $G$，在精度 $s$ 的高斯观察后，预测为 $\hat X$，后验协方差为 $C_s$。则
$$
            \mathbb E|\hat X|^2
                      \le\operatorname{Tr}[G\log(I+s G)].             \tag{3}
$$
由 [Ding、Song、Sun 推论 1.3](https://arxiv.org/abs/2107.09243)，普通符号后验只加任意实场，故逐项 $0\le C_s\le G$。于是
$\operatorname{Tr} C_s^2\le\operatorname{Tr}(G C_s)$。另一方面，线性最小二乘的误差矩阵支配条件均值的平均误差矩阵，所以按矩阵序
$\mathbb E C_s\preceq G(I+sG)^{-1}$。把预测平方的精度导数从零积到 $s$ 即得 (3)。这两种比较使用的序不同。普通律下两层的预测平方乘积可以先在固定记录后分开，但 (1) 中的真实倾斜还不能用这一操作；(3) 也只在逐层求迹后成立。
