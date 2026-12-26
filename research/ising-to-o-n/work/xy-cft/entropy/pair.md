# 反射对角积分的稀疏原角替换

三维自由 XY，$\beta_\chi$。本页采用[非零全格距磁极限](../normalization.md)，从而 $1/2<\Delta<3/4$。不用热迹或标准柱曲率上界。沿用[真内角条件实验](known.md)的 $A,I,X_L$。与普通后验不同，此处报告密度先对真内角取二阶范数，再对报告取一阶范数。所用重权正是[同一反射外场](shared.md)的平方根权。

## 标量与抽样

取 $A$ 为全部真内角或一张真格面，亦可取真内角或真半空间生成的任意记录。对报告 $Y$，以 $\gamma$ 为纯噪声参考。写
$$
  f_A(y)=dP_{Y\mid A}/d\gamma,\quad W(y)=\mathbb E_A f_A(y)^2,\quad
  R(Y;A)=\int\sqrt{W(y)}\,d\gamma(y)\ge1 .
$$
取 $m\ge1$。先按 $\sqrt W\,d\gamma/R$ 取一次报告。给定该报告，独立产生 $m$ 对样本，每对按如下办法产生。

* 按 $f_A(y)^2dP_A/W(y)$ 取一次记录。
* 给定此记录和共同报告，取两份条件独立的原格样本。

记忘掉报告、保留每对的记录及两份样本所得的律为 $\Pi_m(Y;A)$。对[有界标记](sensor.md)保留整份原格样本，对[稀疏原角](raw.md)只保留 $I$ 外全部原角。用 $P$ 表原实验，$G$ 表相应的高斯实验。当 $I$ 与记录支撑的格距至少 $L^{1-\sigma}$ 时，对充分小的 $\sigma,\eta,\delta>0$ 有
$$
 \boxed{\qquad
       |\log R(P;A)-\log R(G;A)|
             +\|\Pi_m(P;A)-\Pi_m(G;A)\|_{\rm TV}
                      \le C_m L^{-\delta},\qquad 0\le t\le L^\eta .
       \qquad}                                                     \tag{1}
$$
特别地，这里控制的是相对误差，未先要求真实对角积分一致有界。

## 成对先验的磁重叠

令 $\Lambda$ 为按真实 $A$ 后取两份条件独立的原格样本所得的律，包含 $A$。在 $\Lambda^{\otimes j}$ 上任取两个不同样本槽 $x,x'$ 和固定矩阵 $\sup_i\|H_i\|\le1$，令
$$
           O=X_L^{-1}\sum_{i\in I}s_i(x)^{\mathsf T}H_i s_i(x').
$$
有有限常数 $B$，对 $t\ge0$，
$$
         \log\mathbb E\exp(t|O|)
               \le C[1+tL^{(p-1)\sigma}+t^2(1+t)^B],
                          \qquad 2\Delta<p<3/2 .                   \tag{2}
$$

按六面拆开 $I$，用 Hölder。固定一面，给任意位置表 $i_1,\ldots,i_n$ 和两组符号 $\tau,\tau'$。将每个实颜色展开为两个角谐波。对相应乘积的期望取绝对值，按两槽条件期望的 Cauchy 及均方平均，不超过
$$
    \tfrac12\sum_{\nu=\tau,\tau'}
         \mathbb E \prod_l z_{i_l}^{\nu_l}
                               z_{\vartheta i_l}^{-\nu_l}.
$$
这里 $\vartheta$ 在记录支撑和这一部之间反射。两槽共用记录时用[真过去平方预测 (3)](known.md)，两槽来自独立组时取无条件预测即可。因各矩阵元模有界，展开 $O^n$ 后对符号求和，得到
$$
       |\mathbb E O^n|\le C^n
            \mathbb E\left(X_L^{-1}\sum_{i\in I}
                                      s_i\cdot s_{\vartheta i}\right)^n .
$$
右侧各阶非负。若报告离记录特别远，反射面仍取离所用这一部 $I$ 至少 $cL^{1-\sigma}$ 且至多 $O(L)$。将 $e^{t|O|}$ 用两个符号的指数和控制，[同场镜像重叠 (7)](../channel/overlap.md)即给 (2)，因为 $X_L$ 与该文单位可比。

## 对报告重权后只付对数代价

用[混合实验](sensor.md#先比较相对熵)的标记份额 $v$ 和高斯份额 $1-v$。令 $L_x(y)$ 为给定完整输入的报告似然。对稀疏原角暂用[局部刷新](raw.md)的有界密度。按每对中两份的顺序写 $x_1,\ldots,x_{2j}$。给定当前报告，一对的律为
$$
          d\nu_y=L_{x_1}(y)L_{x_2}(y)\,d\Lambda/W(y) .
$$
将 $\Pi_j$ 与报告一起保留，其对 $\Lambda^{\otimes j}\otimes\gamma$ 的密度为
$$
             R^{-1}W(y)^{1/2-j}\prod_{r=1}^{2j}L_{x_r}(y).
$$
记 $K=\int\prod_r L_{x_r}\,d\gamma$。如[后验相对熵 (3)](posterior.md)，把给定样本后的报告律与密度 $\prod_r L_{x_r}/K$ 的概率比较，即
$$
 \begin{aligned}
 D(\Pi_j\Vert\Lambda^{\otimes j})
  &\le\mathbb E_{\Pi_j}\log K-\log R
          -(j-1/2)\int(\sqrt W/R)\log W\,d\gamma\\
  &\le\mathbb E_{\Pi_j}\log K .
 \end{aligned}
$$
末式用 $\int(\sqrt W/R)\log W\,d\gamma\ge2\log R\ge0$。

按高斯和 Poisson 母函数展开 $\log K$。所有一次项为零，二次项是 $Ct$ 倍有限个有界矩阵的磁重叠，加上同一倍数的[标记余项 (3)](sensor.md#只需检查哪些磁和)。每个三次及以上的项也是这样的余项。每项中用到的样本槽彼此不同，允许有些槽共用记录。对刷新实验，二次项的一次谐波由单点条件均值改回真角，差额也是[条件余项](known.md#后验替换)。故由该文 (2)，每个余项的 $n$ 阶范数至多 $C_j n L^{-\epsilon}$，对一切充分小的 $\sigma$ 一致。取 $\eta<\epsilon/2$。对固定 $j$，由 (2)、Hölder 及熵变分式，
$$
 \begin{aligned}
 D(\Pi_j\Vert\Lambda^{\otimes j})
      &\le \log\mathbb E_{\Lambda^{\otimes j}} K^2\\
      &\le C_j[1+tL^{(p-1)\sigma}+t^2(1+t)^B],
                      \qquad 0\le t\le L^\eta .
 \end{aligned}                                                      \tag{3}
$$
第一步将 $2\mathbb E_{\Pi_j}\log K$ 的变分上界代回上式。再用一次熵变分，每个上述余项在 $\Pi_j$ 下的一阶绝对矩至多
$$
               C_j L^{-\epsilon}
                      [1+tL^{(p-1)\sigma}+t^2(1+t)^B] .             \tag{4}
$$

## 平方根权的增量

以有限测度 $\mathcal S_m=R\Pi_m$ 工作。单位置省略下标 $i$，$p_r=1+a_r$ 是第 $r$ 个样本槽的标记密度。设
$$
     e=1/2-m,\qquad
     M=\nu_y(p_1p_2)=1+d,\qquad
     d=\nu_y(a_1+a_2+a_1a_2),
$$
其中 $\nu_y$ 对一对样本取平均。沿 $v$ 增加标记次数，对任一模至多一的测试，每位置的增量为在当前 $\sqrt W\,d\gamma\,\nu_y^{\otimes m}$ 内乘
$$
                     \int\left(M^e\prod_{r=1}^{2m}p_r-1\right)d\omega
                                                                    \tag{5}
$$
及 $t/X_L$。标记参考为 $\omega$，$M=0$ 时乘积项作零。由新标记使 $W$ 乘 $M$、每份后验对乘 $p_{2j-1}p_{2j}/M$ 即得。

把 $(1+d)^e$ 展到三次。余项绝对值至多 $C_m |d|^4(1+d)^e$，因 $e<0$ 且 $M$ 有固定上界。乘上 (5) 的非负密度积，先对 $m$ 对取平均，余项至多 $C_m |d|^4 M^{1/2}\le C'_m |d|^4$。若 $M=0$，原项和多项式项都为零。把 $d^4$ 用四对新样本展开，全部位置相加后只出现次数至少四的余项，故可用 (4)。此处先以 $|d|^4=d^4$ 保留有号展开，再对总和的各项取绝对值。

令 $u_r$ 为相应高斯信号，未除 $\sqrt{X_L}$，写
$$
     l_j=u_{2j-1}+u_{2j},\qquad b_j=u_{2j-1}\cdot u_{2j},
               \qquad \bar l=\nu_y(l_1),\quad\bar b=\nu_y(b_1).
$$
增一单位高斯精度的贡献，除去共同因子 $t/X_L$，是
$$
   \sum_{j=1}^m b_j+ e\bar b+\sum_{j<k} l_j\cdot l_k
           +e\sum_{j=1}^m l_j\cdot\bar l+
                               \tfrac12 e(e-1)|\bar l|^2 .          \tag{6}
$$
确实每对的似然积在参考布朗运动下，相对扩散系数是 $l_j$，相对漂移为 $b_j$。$W$ 的系数是 $\bar l,\bar b$，对 $W^e$ 乘全部似然求 Itô 微分得到 (6)。固定格距下信号和密度均有界，新增布朗运动上的相对系数有界。可先条件于所有已读标记，在非零密度处求导再平均。零密度处不会因新增报告而改变。标记增量的绝对积分每位置至多收 $1+\int\sqrt M\,d\omega$，故有限时间积分公式也适用。

(5) 的多项式常数项和一次项积分消失。二次项将每个 $\int a_r a_s\,d\omega$ 换成 $u_r\cdot u_s$，恰是 (6)。其中每一个 $\nu_y$ 平均用一对新的样本。三次及以上、二次替换的误差在位置求和后都用 (4)，测试在位置和外。至多需 $m+4$ 对新旧样本。在混合路径上高斯精度逆向变化，故
$$
    \frac{\|\partial_v\mathcal S_m\|_{\rm TV}}{R}
        \le C_m t L^{-\epsilon}
                   [1+tL^{(p-1)\sigma}+t^2(1+t)^B] .
$$
取测试一先控制 $|\partial_v\log R|$，再归一得 $\|\partial_v\Pi_m\|_{\rm TV}$ 的同阶界。缩小 $\sigma,\eta$，沿 $v$ 积分即得 (1) 的有界标记及刷新版本。刷新实验的剂量按[真角比较](raw.md)取时间 $t/2$ 及 $u_i=\sqrt2\,s_i$。

## 重权不能放大相邻读取

在稀疏原角实验补齐 Poisson 次数表 $\mathbf n$，正次数位置读第一枚真角，后续补独立 Haar。在给定次数表后，以 $r(\mathbf n)$ 表该表的 $R$。对原角和刷新实验分别有
$$
                     r(\mathbf n+e_i)\le C r(\mathbf n).
$$
确实每个新增标记给定 $A$ 与已有报告后相对参考的密度都有固定上界。对新的真角这是单点 Gibbs 密度的混合，因为 $A$ 和此前已读真角均在该位置外。故 $\sqrt W$ 至多相应放大常数倍。

在 $\sqrt W/R$ 权下，计数表律就是原 Poisson 表按 $r(\mathbf n)$ 重权。由上式连续加两枚及 Poisson 移位，任何两相异位置的次数乘积、单位置的二次阶乘矩均至多 $C (t/X_L)^2$。故有重复或相邻读取的概率至多 $Ct^2L^{2p-3}$。在其余表上，原角和刷新实验连同 $A$ 及全部外角的联合分布完全相同，故 $\mathcal S_m$ 在这些表上的贡献也相同。两边坏表质量各除以自身 $R$ 后均小，便同时给出 $\log R$ 和归一后总变差的比较，完成 (1)。

## 格点精度尾的两个区间

在[同场检验 (L)](shared.md)中取 $A$ 为中央真面，$I$ 为镜像盒一侧，改用 $X_L$ 作单位。由 (1) 及两种报告各自随 $t$ 单调，若 $T_L\to\infty$ 且 $T_L\le L^\eta$，则
$$
        \log R(G_{T_L};A)=\log R(P_{T_L};A)+o(1).
$$
这里 $P_{T_L}$ 只读独立随机子集的原角。因而可在该切点把格点对数尾分成两项，先估固定精度至 $T_L$ 的高斯增量，再估从该随机子集补到全部原角时的增量。两项均非负。两项依次趋零再加固定精度的一致界，才给原来的 (L)。尚无后一增量的一致小量。
