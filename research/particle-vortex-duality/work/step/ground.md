# 最细格可移动单位荷的局部 Coulomb 费用

**研究推导，待复核。** 在[可移动点阵](../insertion/budget.md)中允许单位点使用最细格的全部位置。考虑 $\epsilon L$ 趋于固定正数的情形。单点格距量级的相互作用在体积阶仍然可见。本页证明确定的 Coulomb 能的变分极限。下一页用于[真实的可移动单极](mobile.md)。

## 局部费用

$G=G_{\mathbb Z^3}$ 为单位格正 Laplace 的逆，Fourier 乘子
$$
                g(k)=\left(4\sum_{i=1}^3\sin^2(k_i/2)\right)^{-1}
                   \quad(k\in[-\pi,\pi]^3).
$$
用有限支撑的 $q:\mathbb Z^3\to\{0,1,-1\}$，$n_\pm(q)$ 数其正负点，不要求中性。设 $P(q)=(q,Gq)$。对 $a,b\ge0$ 取
$$
 \boxed{\quad
   e_0(a,b)=\inf\left\{\sum_j c_j P(q_j):
           c_j\ge0,\quad
        \sum_j c_j(n_+(q_j),n_-(q_j))=(a,b)\right\}.
 \quad}                                                               \tag{1}
$$
只用有限个 $q_j$。这是凸、一次齐次、对称连续的函数，满足
$$
 \begin{aligned}
   \max\left\{\frac{a+b}{12},G(0)|a-b|\right\}
        &\le e_0(a,b)\le G(0)|a-b|+\frac{\min(a,b)}6,\\
              e_0(a,a)&=a/6,\qquad e_0(a,0)=G(0)a .
 \end{aligned}                                                        \tag{2}
$$
下文只用 (1)，不预设异号数不等时的最优几何。

**证明。** $g\ge1/12$ 给第一种下界。第二种用合并游走。由每个占据站出发作速率一的独立连续时间简单随机游走，一旦相遇即合并，以后使用同一条路径。可给每条有向键独立放置速率 $1/6$ 的箭头时钟，遇到出发箭头便沿之跳跃。任意两枚标记相遇前仍是独立游走，其差是速率二的简单游走。由首次到达零点分解 Green 核，它们最终相遇的概率为 $G(x-y)/G(0)$。因此若 $\mathcal C$ 枚举最后的合并类，
$$
          P(q)=G(0)\,\mathbb E\sum_{\mathcal C}
                             \left(\sum_{x\in\mathcal C}q_x\right)^2
                    \ge G(0)\left|\sum_xq_x\right|.
$$
这里用的是每类代数和为整数。两种下界均传到 (1)。

对边长为偶数 $m$ 的立方，取其中每个站 $q(x)=(-1)^{x_1+x_2+x_3}$，其余为零。$m^{-3}|\widehat q(k)|^2$ 是三个平移至 $\pi$ 的 Fejér 核之积，在归一 Fourier 测度下弱趋于角点质量。$k=0$ 附近的小球中，未归一的 $|\widehat q(k)|$ 有一致常数界，由几何级数分母 $1+e^{ik_i}$ 即得。故虽 $g$ 在零点奇异，仍有 $P(q)/m^3\to1/12$。用这种交错立方处理两数相同部分，剩余用孤立点，给上界。凸性、齐次性和对称性由定义，内部连续性由有限凸性，边界连续性由两界相合。$\square$

对紧立方 $D$ 上两份正有限测度，写
$$
  \mathcal B(\mu^+,\mu^-)
       =\int_D e_0\left(\frac{d\mu^+}{d\nu},
                          \frac{d\mu^-}{d\nu}\right)d\nu,\qquad
                          \nu=\mu^++\mu^- .
$$
该函数在弱测度拓扑下为下半连续凸函数。确实它等于所有连续函数 $f_\pm$ 的
$\int f_+\,d\mu^++\int f_-\,d\mu^-$ 的上确界，约束为每个位置都满足 $f_+a+f_-b\le e_0(a,b)$ 对全部 $a,b\ge0$。验证时先将 $e_0$ 在 $a+b=1$ 的线段上从下用有限组支撑线的最大值一致逼近，这由闭凸齐次性和紧性得到。再依达到最大值的最小编号作可测分片，用有限测度的紧内逼近及连续单位分割改成连续的支撑系数组合即可。这个表示也说明对两份测度使用同一概率转移核不会增加 $\mathcal B$。

## 变分极限

宏观格距为 $\Delta=\epsilon/L$，$N,L\to\infty$，并取
$$
                 \epsilon=d5^{-N},\qquad \epsilon L\to\beta\in(0,\infty).
$$
$\beta$ 在这里是长度乘积的极限。最细对偶格在宏观坐标为 $\Delta(\mathbb Z^3+\omega)$，$\omega$ 可任意平移。点表为 $q$，所有非零位置在固定有内点闭立方 $D$ 内。取总变差不超过 $K L^2$，定义
$$
     \mu_L^\pm=L^{-2}\sum_{q(x)=\pm1}\delta_{\Delta(x+\omega)},
               \qquad \mathcal P_L(q)=L^{-2}P(q).
$$
当 $\mu_L^\pm\rightharpoonup\mu^\pm$，有
$$
 \boxed{\quad
     \liminf_{N,L\to\infty}\mathcal P_L(q)
       \ge \beta\|\mu^+-\mu^-\|_{\dot H^{-1}}^2
                               +\mathcal B(\mu^+,\mu^-).
 \quad}                                                               \tag{3}
$$
这里 $\|f\|_{\dot H^{-1}}^2=(2\pi)^{-3}\int |\widehat f(\xi)|^2|\xi|^{-2}d\xi$，允许无穷。对中性表有以下带配对的恢复结论。给定 $D^2$ 上质量为 $\lambda\ge0$ 的正测度 $\gamma$，其两份边际为 $\mu^+,\mu^-$，若 (3) 右边有限，则存在恰 $\lfloor\lambda L^2\rfloor$ 对互异点，$\gamma_L=L^{-2}\sum_j\delta_{(z_j^+,z_j^-)}\rightharpoonup\gamma$，且 (3) 取到极限等号。$\lambda=0$ 直接用空表。这里的 $K$ 可取 $2\lambda$。

下界的难处是切块后不能丢弃所有跨块作用再加上完整宏观场能，异号点之间有负相互作用。下面把小立方的自能平均到不同方向及多个尺度，给出精确系数一的频率比较。


## 旋转和平移平均后的格核

在格步单位，用边长 $r\ge2$ 的欧氏立方铺满 $\mathbb R^3$。先将铺分任意均匀旋转，再以均匀平移取一份原点余类，所有格点保持原位。两点差 $x$ 时同属一格的概率为
$$
        w_r(x)=\mathbb E_R\prod_{i=1}^3
                       (1-|(Rx)_i|/r)_+ ,
$$
$R$ 服从旋转群的 Haar 概率。当 $Q$ 遍历铺分立方时，
$$
     \mathbb E\sum_Q P(q\mathbf1_Q)
            =\sum_{x,y} q(x)G(x-y) w_r(x-y)q(y).
                                                                    \tag{4}
$$
该格核的乘子为 $g_r=g*p_r$，卷积在三环面上用归一测度。$p_r$ 是 $w_r$ 的格 Fourier 变换，非负，归一积分是一。记 $|k|$ 为环面中到零的距离。则
$$
                        p_r(k)\le c_1 r^3(1+r|k|)^{-4}.
                                                                    \tag{5}
$$
先在连续变量上变换，得
$$
            r^3\,\mathbb E_R\prod_{i=1}^3
                  \operatorname{sinc}^2\big(r(R\xi)_i/2\big),
                        \qquad \operatorname{sinc}(v)=\sin(v)/v .
$$
对单位球按最大绝对坐标分六片。该坐标的因子至多 $c_2(1+r|\xi|)^{-2}$，其余两坐标给有界密度的平面投影。每一因子沿本坐标积分又至多 $c_2(1+r|\xi|)^{-1}$。这证明连续版 (5)，右边可积。将连续变换按 $2\pi$ 整数倍平移相加即得 $p_r$，因为这些和的 Fourier 系数由连续反演给出，正是 $w_r$ 的格限制。各非主像总和为 $O(1/r)$，在基本立方中仍满足 (5)。

令 $\kappa=|k|>0$。有
$$
 \begin{aligned}
          g_r(k)&\le c_3 r^2,\\
          \frac{g_r(k)}{g(k)}
                    &\le 1+c_3\frac{\log(2+r\kappa)}{r\kappa}
                                  \quad(r\kappa\ge1).
 \end{aligned}                                                       \tag{6}
$$
第一式把 $|k-u|<1/r$ 和补集分开，近端用 $p_r\le c_1r^3$ 及 $g\le c_4|k-u|^{-2}$，另一端用 $\int p_r=1$。第二式在 $|u|\le\kappa/2$ 用
$$
    |g(k-u)-g(k)|\le c_5\kappa^{-3}|u|,\qquad
    \int_{|u|\le\kappa/2}|u|p_r(u)\frac{du}{(2\pi)^3}
                          \le c_6 r^{-1}\log(2+r\kappa).
$$
在 $|u|>\kappa/2$、$|k-u|\le\kappa/2$ 的部分，用 $p_r\le c_7/(r\kappa^4)$ 和 $g$ 在该球的一次积分 $O(\kappa)$。两距离皆大时用 $g\le c_8/\kappa^2$ 及 $p_r$ 的尾质量 $O(1/(r\kappa))$。最后用 $g(k)\ge\kappa^{-2}$ 即得。

取 $J=\lfloor\frac14\log_2(1/\Delta)\rfloor$，令 $\bar g$ 是 $g_{2^j}$ 在 $J\le j\le2J$ 上的算术平均。有
$$
 \begin{aligned}
       \bar g(k)&\le(1+c_9/J)g(k) &&\text{处处几乎成立},\\
       \bar g(k)&\le c_9 T^2\Delta\,g(k)
                                  &&(0<|k|\le T\Delta).
 \end{aligned}                                                       \tag{7}
$$
对 $2^j\kappa<1$ 使用 $g_{2^j}/g\le c_3 2^{2j}\kappa^2$，这些项总和至多常数。其余每项中 (6) 第二式的误差也有有界总和。最后一行只用 $2^{2J}\le\Delta^{-1/2}$ 及第一种界。这说明在相对体积系数一的精度下仍能从切块费用外保留任意固定宏观低频。

## 能量下界

以 $\mathbb E_*$ 表 (4) 及 (7) 的两层平均，$T>0$ 暂固定。由 (7)，
$$
 \begin{aligned}
   \mathcal P_L(q)\ge{}&
       (1+c_9/J)^{-1}\mathbb E_*\, L^{-2}\sum_Q P(q\mathbf1_Q)\\
      &+(1-c_9T^2\Delta)L^{-2}
          \int_{|k|\le T\Delta}g(k)|\widehat q(k)|^2
                                               \frac{dk}{(2\pi)^3}.
 \end{aligned}                                                       \tag{8}
$$
第二行中 $k=\Delta\xi$，$\widehat q(\Delta\xi)$ 的模为 $L^2|\widehat{\mu_L^+-\mu_L^-}(\xi)|$，平移只给公共相位。$\Delta^2g(\Delta\xi)\to|\xi|^{-2}$，有同阶可积支配，且 $L^2\Delta\to\beta$。故此行趋于 $\beta$ 乘 $\dot H^{-1}$ 积分在 $|\xi|\le T$ 的部分。

第一行中对每一份铺分，把同一 $Q$ 中的两类点质量都压到该盒一枚已有位置，得 $\widetilde\mu_L^\pm$。位移至多 $c_{10}\sqrt\Delta$，故对任意铺分序列均有弱极限 $\mu^\pm$。由 (1) 的定义及齐次性，
$$
       L^{-2}\sum_Q P(q\mathbf1_Q)
                     \ge\mathcal B(\widetilde\mu_L^+,\widetilde\mu_L^-).
$$
右边的下极限至少为 $\mathcal B(\mu^+,\mu^-)$，且对所有铺分一致，否则逐层选一份违反的铺分即矛盾。因此平均后仍是这个下界。取 (8) 的下极限再送 $T\to\infty$ 得 (3)。


## 由有限簇恢复任意配对

记 $\rho=\mu^+-\mu^-$，先假设 $\|\rho\|_{\dot H^{-1}}<\infty$。对 $\gamma$ 的两个端点作同样的小比例向内收缩，**保持质量**。随后两端各自独立地卷积同一光滑概率核，半径足够小使位置仍在 $D$ 内。这给弱近似，散度表在 $\dot H^{-1}$ 强收敛，因推前的 Fourier 变换只改变相位和统一伸缩，伸缩在带权 $L^2(|\xi|^{-2}d\xi)$ 中强连续，卷积用支配收敛。$\mathcal B$ 由共同推前和共同平滑均不增。再将 $D$ 分为有限个半开立方 $D_i$ 并指定最外壁的归属，保留各 $D_i\times D_j$ 的质量，改成各矩形上的均匀密度。两份边际变成分区平均，仍不增加 $\mathcal B$。网孔变小时，光滑散度表的平均在 $L^2$ 和 $L^1$ 中收敛，故在 $\dot H^{-1}$ 强收敛，低频用 $L^1$，高频用 $L^2$。因此可充分逼近原 $\gamma$ 和 (3) 右侧的费用。这里使用 $\mathcal B$ 的下半连续性以得费用收敛。

固定这样一份分区和矩形质量 $m_{ij}$，用 $a_i,b_i$ 表两份边际在 $D_i$ 的质量。给定任意 $\delta>0$，分别在 (1) 选有限份簇 $q_{i,l}$ 和系数 $c_{i,l}$，准确实现 $a_i,b_i$，并使
$$
                \sum_{i,l} c_{i,l} P(q_{i,l})
                    \le \sum_i e_0(a_i,b_i)+\delta .
$$
允许有单点簇和非中性簇。取整数 $m_{ij,L}$，距 $L^2m_{ij}$ 不超过一，和为 $\lfloor \lambda L^2\rfloor$，在零项保持零。向下取整后按余数所需数目补一即可。于是两份边际所要求的点数分别为 $L^2 a_i+O(1), L^2 b_i+O(1)$。在 $D_i$ 先用 $\lfloor(L^2-c_*)c_{i,l}\rfloor$ 份各类簇。取固定 $c_*$ 足够大，使非零边际的已用数不超过所需数目。缺额用相应符号的孤立点补齐，各有 $O(1)$ 个。

宏观位置安排如下。每一 $D_i$ 内各类簇按给定数量近似均匀散开，簇心间保持 $\ge c L^{-2/3}$，簇心与 $D_i$ 壁保持同阶间隔，$c>0$ 可依赖固定的分区和选簇。具体可沿各轴将 $D_i$ 再等分为 $\lfloor L^{1/6}\rfloor$ 段，对每一类把份数尽可能均分到各小立方，相差至多一。每只只需容纳 $O(L^{3/2})$ 份簇，取小立方中步长 $2c L^{-2/3}$ 的网点并留一层余地就够，取 $c$ 充分小。把各中心移到最近的实际格点，再按有限簇的格步位移排开各点。所用簇的直径上界固定，宏观位移 $O(\Delta)=o(L^{-2/3})$，所以所有点互异。两份边际各自趋于给定分区的均匀密度。按 $m_{ij,L}$ 任意配对，即准确给出当层所需矩形计数。虽然本步骤不控制单个矩形内部配对，最后让分区网孔趋零即可得到原 $\gamma$。

簇内的 $L^{-2}$ 能量和趋于上式左侧。簇间按真实格 $G$ 计算。在距宏观对角至少 $\eta>0$ 处，
$$
      \Delta^{-1}G(x-y)
           =\frac{1}{4\pi|\Delta(x-y)|}+o(1)
$$
一致成立，由[格 Green 核渐近](../gauge/chart.md#紧支弦的极限)。对两份符号测度的乘积取极限，注意 $L^2\Delta\to\beta$。近端对每个已用点，半径 $r$ 的宏观球中其它簇的点数至多 $c_{11}L^2 r^3$，因为 $r<c L^{-2/3}/2$ 时没有其它簇，余下用簇心间距和每簇的固定点数上界。按倍减壳及 $|G(x-y)|\le c_{12}/|x-y|$，距宏观对角小于 $\eta$ 的簇间绝对能除以 $L^2$ 后至多 $c_{13}\eta^2$。常数允许依赖本份分区和簇。故簇间能的极限就是 $\beta$ 乘该分区散度场的 Newton 能。把此构造逐次用于网孔和 $\delta$ 变小的近似，取对角列，得 $\limsup$ 不超过 (3) 右边。下界已证，恢复完成。$\square$
