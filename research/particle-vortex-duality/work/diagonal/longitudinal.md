# 连续后再远距时的单一角方向

**研究推导，待复核。** 将[中性点荷相关](crossing.md#结论)用于[分离积的留数](product.md#分离积)。设 $t>0$ 为[压强可微点](../convex/unique.md#结论)及各固定层的普通质量，并避开中性点荷结论和[各层中性首项](neutral.md#结论)的例外集。这些要求在几乎处处成立。先取每层的热力学极限。主要假设只是一枚单位荷的物理平台严格正，
$$
       \liminf_{N\to\infty} M_{\epsilon,1}>0,\qquad
         M_{\epsilon,b}=\epsilon^{-2\Delta_b} e^{b^2G_*/c}\,m_b .
$$
因此在[一个有限门槛以上](crowd.md#结论)的几乎每个 $t$ 适用。使用 $c=c_e^2\epsilon,\ c_e=e/(2\pi)$，不在定标中再乘逐点常数。

## 结论

每个整数 $b\ne0$ 都有 $M_{\epsilon,b}\to M_b>0$。令 $\gamma_b=\sqrt{M_b}$，记
$$
       B_b=\epsilon^{-\Delta_b}e^{b^2G_*/(2c)}Z^b\overline U_b,\quad
       F_b=B_b-\sqrt{M_{\epsilon,b}}
                   =\mathcal L_{\epsilon,b}+i\mathcal T_{\epsilon,b}.
$$
各纵横标号的分离配对去格距极限唯一。对任意有限实线性组合
$$
             W_\epsilon=\sum_b
                  (d_b\mathcal L_{\epsilon,b}+h_b\mathcal T_{\epsilon,b}),
                  \qquad v(W)=\sum_b h_b b\gamma_b ,
$$
令 $C_W(x)$ 为 $E W_\epsilon(0)W_\epsilon(x/\epsilon)$ 的物理分离极限，$\mu_W$ 为[横向积分谱 (3)](goldstone.md#一维正谱)。存在与所取组合无关的单个常数 $\lambda_t$ 满足
$$
  \boxed{\quad
     \lim_{|x|\to\infty}4\pi |x| C_W(x)=\mu_W(\{0\})
               =\lambda_t\,v(W)^2,\qquad
                   \frac1{c_e^2 w_t}\le\lambda_t<\infty .
       \quad}                                                       \tag{1}
$$
$w_t$ 是真磁通除以 $c_e$ 后的 [Maxwell 留数](../gauge/spectrum.md#两个随质量单调的量)。因此该实矩阵只有一条非零方向。若 $v(W)=0$，横向积分谱的零原子与去格距交换，且对格距和远距的任意共同速度有
$$
        \lim_{\epsilon\to0,\ R=\epsilon |z|\to\infty}
                       R E W_\epsilon(0)W_\epsilon(z)=0 .            \tag{2}
$$
全部可能不交换的留数只剩单个单位荷横向系数。固定空间点转移谱中平台的零原子另由[平台锁定](plate.md#零能原子)交换，没有额外条件。

## 不变相位与分离点极限

各个严格正下界由[荷子群](inherit.md#参数和结论)给出。各层的 $S_{\epsilon,b}(x)$ 在正物理间隔按[定标单极极限](../convex/unique.md#结论)收敛，故[锁定式 (5)](lock.md#物理尺度的锁定)给出唯一平台。用到的上界在任一非负紧质量段内只靠[棋盘上界](../bound/chess.md#结论)和正间隙预测，正下界现已由假设推出。

给定分离的任意有限位置表，记 $P$ 是各自乘单点定标后尚未消去不变相位的角乘积，总荷 $b$。若 $b\ne0$，则
$$
    E[P\overline U_b]
      =\frac{1}{\sqrt{M_{\epsilon,b}}}
        E[P\,\epsilon^{-\Delta_b}e^{b^2G_*/(2c)}
                                      Z^{-b}_{z/\epsilon}]
                                      +O_P(|z|^{-1})
                                                                    \tag{3}
$$
在物理距离 $|z|$ 足够大时成立。确实把两份标号都消去相位，用[两团正间隙估计](crowd.md#结论)即可。常数对给定分离紧集一致，$\sqrt{M_{\epsilon,b}}$ 有正下界。固定 $z$ 后右边期望是已知的中性极限，再送 $|z|\to\infty$ 即得左边唯一。$b=0$ 直接使用中性极限。特别一切所用标号的交叉分离二点有极限。这里没有先假设连续单点读数与无穷远相位能作普通随机变量乘积。

## 留数的加法

由[正时间谱及共同远距 (6)](goldstone.md#共同远距极限)，左侧第一极限存在且等于非负的 $\mu_W(\{0\})$。以其极化给实标号作半内积，取商记作 $[W]$。作复线性延拓时范数取 Hermite 范数。反号对称消去任意纵向与横向之间的混合项。

取固定互异整数 $j_i$，荷表满足 $\sum b_i=0$。在物理间距 $A$ 上取 $x_i=j_i A e_1$，各层用最近的偶格步间距。记 $P_A=\prod_i B_{b_i}(x_i)$。本式中不变相位完全消掉，因此固定 $A$ 时有
$$
      \lim_{|z|\to\infty}4\pi |z|
            \lim_{\epsilon\to0}\operatorname{Cov}
                      (P_A,\tau_z\overline{P_A})=0 .               \tag{4}
$$
这里 $\operatorname{Cov}$ 双线性，$z$ 是物理平移。由[中性点荷首项 (1)](crossing.md#结论)乘两份固定的定标期望即可。

对 (4) 用[分离积 (1)–(2)](product.md#分离积)，得
$$
                       \sum_i [F_{b_i}]/\gamma_{b_i}=0 .            \tag{5}
$$
详细说明极限次序。取递增的 $A_j\to\infty$，每次先令物理 $|z_j|/A_j\to\infty$，使 (4) 以及各单项平移二点离其留数值的误差至多 $1/j$。各单项的偏移 $x_i-x_{i'}$ 固定于本次送远距以前，故[全方向极限 (6)](goldstone.md#共同远距极限)可用。然后令格距足够小，逼近本次所用的有限个读数，包括乘上 $4\pi |z_j|$ 的值。同时在物理长度 $A_j$ 的重标下，使二点收敛逼近其连续值，覆盖离零的递增紧集即可。于是该列满足[调和条件](harmonicity.md)，因先连续再红外时所有二点均由上述留数给出调和极限。沿这条列，中心化乘积中的多因子余项由分离积 (2) 消失。剩余项正是 (5) 左边的范数平方乘 $\prod_i M_{b_i}$，故必为零。

依次取 $(b,-b)$ 和 $(b,b',-b-b')$。第一式给 $[\mathcal L_b]=0$，第二式给 $[\mathcal T_b]/\gamma_b$ 对整数荷可加。于是
$$
                [\mathcal T_b]= b\gamma_b[\mathcal T_1]/\gamma_1 .
$$
取 $\lambda_t=\|[\mathcal T_1]\|^2/M_1$，下界由[磁通不等式 (7)](goldstone.md#磁通的系数与两个时间谱)。这证明 (1)。

## 留数交换的范围

若 $v(W)=0$，由[原子上半连续及四个判据](goldstone.md#何时可交换留数)知
$$
  \mu_{\epsilon,W}(\{0\})\to0,\qquad
  \lim_{\eta\downarrow0}\limsup_{\epsilon\to0}
                  \mu_{\epsilon,W}((0,\eta])=0 .
$$
同页另两个判据即 (2) 和固定空间点正能谱满足
$\nu_{\epsilon,W}((0,\eta])/\eta\to0$
对任意共同序列成立。因此所有共同长波子列在角侧只能有同一条方向。更明确地，令 $W_1=\mathcal T_1/\gamma_1$。对任意 $\epsilon\to0,R\to\infty$，
$$
   4\pi R\, E W_\epsilon(0)W_\epsilon(z)
       =v(W)^2 D_{\epsilon,W_1}(\lfloor |z|\rfloor)+o(1),
          \qquad R=\epsilon|z|.                                    \tag{6}
$$
确实 $W-v(W)W_1$ 的 $D$ 读数趋零，$D_{\epsilon,W_1}$ 有界，而同一正时间的 $D$ 由转移构成正半定矩阵。对其用 Cauchy–Schwarz 及[共同远距式 (4)](goldstone.md#共同远距极限)即可。令 $\lambda_{\epsilon,t}$ 为[各层先送远距的系数](product.md#固定格距的秩一结论)。由单调夹逼，
$$
    \liminf_{\epsilon\to0}\lambda_{\epsilon,t}
       \le\liminf D_{\epsilon,W_1}(\lfloor |z|\rfloor)
       \le\limsup D_{\epsilon,W_1}(\lfloor |z|\rfloor)
       \le \lambda_t .
$$
左端用 $M_{\epsilon,1}/M_1\to1$。以 $\bar U_\epsilon=U_\epsilon/(c_e^2\epsilon)$ 表动能归一的真磁通低频量。由[层留数上界 (3)](../current/floor.md#结论)及[固定层磁通下界](decay.md#结论)进一步得到
$
       \frac1{c_e^2 w_t}
             \le \frac1{c_e^2\liminf_\epsilon \bar U_\epsilon}
             \le \limsup_\epsilon\lambda_{\epsilon,t}
             \le \lambda_t ,
        \qquad
       \liminf_\epsilon\lambda_{\epsilon,t}\ge\frac1{c_e^2 w_t} .
$
故若另证 $\lambda_t=1/(c_e^2 w_t)$，则两种留数和全频下界均可交换，后者还用[低频与全频比较](../current/zone.md#结论)。此处尚未由秩一性推出该饱和等式。
