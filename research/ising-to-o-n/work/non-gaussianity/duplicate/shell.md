# 小簇上逐胞投影的正矩阵上界

**研究推导，待复核。** 用[内部符号簇的偏置](weight.md#结论)的三维最近邻球面设定。固定有限 $N\ge3$，在偶周期磁化率端点先取偶周期热力学极限，假定 W，沿可积二荷纪录 $1<\rho<3/2$ 及共同子列，以足够大的有限偶周期图逼近。保留有界压强水平、$q_*-q\ge\vartheta s$、$s=1-q\ge\tau$、$\epsilon=\sqrt{\tau/s}$、$r=s+\epsilon$、$\eta|h|\le L$。$K$ 为初始单层的归一磁核，$T$ 为在该层先加 $h\cdot M$ 后的横轴二点，$Q$ 为补偿实场下的双层图。本页只处理一根横轴。

## 结论

取第二层内部 FK 的小簇 $a_C=v^{\mathsf T}w_C<s$，记 $W$ 为各 $w_C$ 作为列的矩阵。对 $0<\delta\le1$，按[逐胞投影](../harmonic/cell.md#低空间模式与一层内部的符号簇)作正交投影 $F$，$D=I-F$。$F$ 在各胞投向 $v$ 的限制，$\delta R<1$ 时取 $F=I$。下文 $c,c_0>0$ 可只依赖 $\rho$。存在只读第二层和内部开边的两个**逐项非负且半正定**的实矩阵 $\Lambda_0,\Lambda$，对所有 $u\ge0$ 同时有
$$
 \boxed{\quad
      (u,W^{\mathsf T}(K+FKF)W u)\le (u,\Lambda_0 u),\qquad
      (u,W^{\mathsf T}D T D W u)\le (u,\Lambda u).
     \quad}                                                        \tag{1}
$$
对 $\delta\ge\tau$，任意固定 $1\le p<\infty$，有
$$
 \boxed{\begin{aligned}
      \big\|\,\|\Lambda_0\|_{\rm op}\big\|_p&\lesssim_p s,
     &\|\operatorname{tr}\Lambda_0\|_p&\lesssim_p s^{c_0},\\
      \big\|\,\|\Lambda\|_{\rm op}\big\|_p&\lesssim_p s\delta^c,
     &\|\operatorname{tr}\Lambda\|_p&\lesssim_p s^{c_0}\delta^{-c}.
 \end{aligned}}                                                     \tag{2}
$$
可取 $c_0=(1-\rho/3)/2$，$c$ 充分小。于是 $\delta=r^\theta$、$\theta>0$ 充分小时可同时获得 $o(s)$ 的算子范数与 $o(1)$ 的迹，均有固定幂次。注意 (1) 只要求正象限上的二次型序。

## 盒质量与算子范数

每一二进档 $1/R\le t\le1$ 按[双差分 (9)](../harmonic/cell.md#在核的两个变量上同时取差分)所用的距离 $d_{ij}$ 取边长 $O(tR)$ 的盒族 $\mathcal B_t$，重叠有界，覆盖所有 $d_{ij}\le tR$ 的点对。比如用边长 $\lceil tR\rceil$ 的胞，各向外放大固定倍。$t=1$ 直接取整盒。写
$$
      v_B=v\mathbf1_B,\qquad U_t=\sum_{B\in\mathcal B_t}v_B v_B^{\mathsf T},
      \qquad A_{BC}=v_B^{\mathsf T}w_C .
$$
此处 $B$ 指空间盒。上界中用到 $K(v_B,v_B)\lesssim t^{6-\rho}$，由逐距估计求和即可。

取 $0<\xi<\min(3-3\rho/2,1-\rho/2)$。由[偏置总量 (1)](weight.md#结论)，$s^{-1}\sum_C a_C^2$ 有所有固定矩，故在[非负列包络 (3)](weight.md#自选列的包络)取 $\gamma_C=a_C/s$。于是
$$
          \left\|\sum_C A_{BC} a_C\right\|_p
                             \lesssim_p s\,t^{3-\rho/2}.
$$
取 $t^{-3}$ 量级的盒数和全部尺度的上确界，得到一个有全部固定矩的共同因子 $U_*\ge1$，
$$
  \|W^{\mathsf T}U_t W\|_{\rm op}
       =\|A A^{\mathsf T}\|_{\rm op}
       \lesssim\max_B\sum_C A_{BC}a_C
                  \le s U_* t^{3-\rho/2-\xi}.                      \tag{3}
$$
第一步不等式用行和，因每列的和至多为 $C' a_C$。最后一步先对任意 $p>3/\xi$ 用 $p$ 次幂求和，再包括较低阶。

取任意非负单位列 $u$，置 $g=Wu/\sqrt s$，则
$$
           \sum_i v_i g_i\lesssim \sqrt{U_*},\qquad
           \sum_{d_{ij}\le tR} v_i g_i v_j g_j
                         \lesssim U_* t^{3-\rho/2-\xi}.             \tag{4}
$$
对 $Fg$ 或 $g+Fg$ 的同样两项也成立。$F$ 恰好在每胞内保持总质量，按 $v_i^2$ 比例摊平。故距离档不小于 $\delta$ 时只需把覆盖尺度增大常数倍。$t<\delta$ 时，摊平后的点对质量至多为邻胞总质量乘积的和乘 $C(t/\delta)^3$。邻胞的和按 (4) 至多为 $C U_* \delta^{3-\rho/2-\xi}$，即得。混合项也可对每盒内的质量用平方和。下文均以 (4) 的共同因子计费。

定义
$$
     \mathcal K=\sum_t t^{-\rho} U_t,\qquad
     \mathcal K_\delta=\sum_t t^{-\rho}\min(1,\delta^2/t^2)U_t,
                    \qquad E=I+F .
$$
逐项有 $K\lesssim\mathcal K,\ |D K D|\lesssim\mathcal K_\delta$，由核界及同一双差分。故 $\Lambda_0=C_0 W^{\mathsf T} E \mathcal K E W$ 取固定大常数即满足 (1)。由 (4) 和 $a=3-3\rho/2-\xi>0$，
$$
           \|\Lambda_0\|_{\rm op}\lesssim s U_*,
         \qquad
           \|W^{\mathsf T}\mathcal K_\delta W\|_{\rm op}
                                    \lesssim s U_* \delta^{a}.     \tag{5}
$$
这里矩阵逐项非负，算子范数只需测试非负单位列。

## 小簇的迹

设 $H_t=\operatorname{tr}(W^{\mathsf T}U_t W)$。有
$$
        H_t\lesssim\sum_C a_C^2,\qquad
              \mathbb E_Q H_t\lesssim t^3+s t^{3-\rho}.
$$
第一式对各簇的质量平方求和即可。第二式用[内部连通的逐项比较 (6)](../harmonic/cell.md#低空间模式与一层内部的符号簇)，$\mathbb E_Q W W^{\mathsf T}$ 逐项至多为 $Q$ 下单层横向二点。每一盒上以 $v_B$ 测它，得 $O(t^6+s t^{6-\rho})$，再乘盒数。

后一上界也适用于 $\|H_t\|_p$。确实按所有振幅在整张双层图上抽该轴的 FK 边，第二层内部的边有正确边缘。在看全图簇号前，$\sum_C (v_B^{\mathsf T} w_C)^2$ 至多为 $(v_B^{\mathsf T} X')^2$ 的条件期望，全图合并了若干内部簇且各列非负。用条件 Jensen 和横轴非负窗的单变量次高斯矩，再对各盒相加即可。由 (1) 所引的小簇质量界，
$$
   \left\|\operatorname{tr}(W^{\mathsf T}\mathcal K W)\right\|_p
         \lesssim_p \sum_t t^{-\rho}
                   \min\{s,t^3+s t^{3-\rho}\}
         \lesssim s^{1-\rho/3}.                                     \tag{6}
$$
最后以 $s^{1/3}$ 分档，使用 $3-2\rho>0$。若把 $W$ 换成 $E W$，上界只是多一个常数，按 (4) 中摊平的同一计算逐列处理即可。具体说小于 $\delta$ 的全体档给 $C\delta^{-\rho}$ 乘上距离不超过 $C'\delta R$ 的点对质量，大档只改覆盖倍数。故两种迹均有 (6)，也适用于将 $\mathcal K$ 换成 $\mathcal K_\delta$。

## 两枚真点的零场亏损

为在带场核上使用 (5)，需要原零场的矩阵
$$
    S_{ij}=v_i v_j-\tfrac12\mathbb E[\zeta_i\zeta_j\bar\zeta_v^2],
            \qquad \zeta_i=(Y_i^1+\mathrm iY_i^2)/\sqrt2 .
$$
由[两对正性及单窗比较](../harmonic/strong.md#一张有限图上的比较)，$S$ 半正定、逐项非负，且 $S(v,v)=\tau^2$，$S(u,u)\lesssim\tau K(u,u)$ 对 $u\ge0$ 成立。另有内区界。取 $b=1/32$，若两点距格盒边界及彼此均至少 $R\tau^b$，则
$$
                     S_{ij}\lesssim \tau^{3/2} v_i v_j .           \tag{7}
$$

给出允许边界距离也收缩的细节。用[两处标记的内区插值](../harmonic/chart.md#结论)，只需两枚单荷真点及固定两条主磁腿。因总荷平衡，$\mathbb E[\zeta_i\zeta_j\bar\zeta_v^2]=2\mathbb E[\zeta_i\zeta_j(M^1)^2]$。令 $L_0=R\tau^b,\ H=\lfloor R\tau^{2b}\rfloor$。有 $\tau\gtrsim R^{-9/2}$，见[主窗亏损的单点下界](../harmonic/point.md#化为对数个主磁腿)，因此 $H$ 至少是 $R$ 的固定正幂。对 $R^3 S_{ij}$ 逐一在六个坐标各用宽度 $H$，可用次数 $O(\log(1/\tau))$ 的单变量多项式逼近，格点误差 $O(\tau^4)$。说明替换。

* 下界距离及内区余量均用固定倍数的 $L_0$。在[主窗差分 (4)](../harmonic/chart.md#主磁窗仅沿一条坐标的内区差分)的证明中，截断取 $cL_0/(1+p)$，得到每级代价 $(C(1+p))^C/L_0$，并允许总幅度多出 $(R/L_0)^C$。确实近项的每次卷积仍付 $C/R$，只有退出递推时的一次远项需要空带振幅，因此该幂不随 $p$ 累乘。
* 两处两枚单荷的物理核按 $R^3$ 归一即为[该插值式](../harmonic/chart.md#固定数目的真点和任意多的体窗腿)的有界倍数，因单层算子范数与 $R^3g_R$ 同阶。每条空带用 $cL_0/(1+p)^C$，每级差分的 $R^{-1}$ 换为 $L_0^{-1}$，总幅度多出 $(R/L_0)^C$，由该文 (2)–(3) 直接给出。体窗只有两条。故分开投影时，单次插值总误差至多
  $$
           (R/L_0)^C (C(1+p))^{C(1+p)} (H/L_0)^p .
  $$
* 若目标坐标的投影不足，按[面对角外推](../harmonic/chart.md#用一条面对角空带处理切向退化)，外推半径取小常数倍 $L_0$，移动后保留内区余量及真点间距。次数 $k$ 的外推仍给 $C^k$ 倍权和及 $4^{-k}$ 倍振幅的余项。取 $k$ 为充分大倍数的 $(\log(1/\tau))^2$、$p$ 为更大固定倍数的 $\log(1/\tau)$，便得所说误差。$R^3 v_i v_j$ 直接用第一步。

取[六坐标消矩](../harmonic/point.md#把积分界用于六个坐标)的乘积权，每坐标上界 $C(1+|\log\tau|)^2/H$，逐次还原到真点。对误差仍只损失固定对数幂。由 $S$ 非负、$v_i\asymp R^{-3/2}$ 和 $S(v,v)=\tau^2$，得到
$$
 R^3 S_{ij}\lesssim (1+|\log\tau|)^{12}
             \left[\tau^4+\tau^2(R/H)^6\right]\lesssim\tau^{3/2}.
$$
这是 (7)。空间插值只用零场全格态，每个 $R$ 后取足够好的有限图逼近即可。

## 把亏损估计到小簇上

置 $f=Eg$，仍满足 (4)。先求和距离至多 $R\tau^b$ 的项。按这一尺度取覆盖盒，各盒用 $S\lesssim\tau K$ 于非负列 $f\mathbf1_B$，用 $S$ 逐项非负得
$$
      \sum_{d_{ij}\le R\tau^b} S_{ij} f_i f_j
                   \lesssim \tau U_* \tau^{ba}.
$$
确实 $K$ 的距离档求和只需至固定倍数的 $\tau^b$，使用 (4)。对边界层内的 $f_\partial$，共需 $O(\tau^{-2b})$ 个同尺度盒，故
$$
     \sum_i v_i(f_\partial)_i
        \lesssim\sqrt{U_*}\,\tau^{b(1-\rho/2-\xi)/2} .
$$
为估计 $K(f_\partial,f_\partial)$，在小于 $\tau^{b'}$ 的距离按 (4) 求和，其余用边界总质量的平方。取 $0<b'<b(1-\rho/2-\xi)/(2\rho)$，于是
$$
    K(f_\partial,f_\partial)\lesssim U_*
       \left(\tau^{b'a}+\tau^{b(1-\rho/2-\xi)-\rho b'}\right).
$$
用 $S$ 的半正定性及 $S(f,f)\lesssim\tau K(f,f)\lesssim\tau U_*$ 对至少一端在边界层中的总和作 Cauchy。余下的远距内区用 (7)。由此有 $b_0>0$ 只依赖 $\rho$，使得
$$
      S(f,f)\lesssim U_*\,\tau^{1+b_0},\qquad
           \|W^{\mathsf T} E S E W\|_{\rm op}
                         \lesssim s U_*\,\tau^{1+b_0}.              \tag{8}
$$
后一步因矩阵逐项非负。它的迹至多 $C\tau\operatorname{tr}\Lambda_0$，逐列用非负窗即可。

## 构造上界

对任意 $w\ge0$，用[强场比较 (2)](../harmonic/strong.md#一张有限图上的比较)，在 $w,Fw,w+Fw$ 处极化，因为 $|h|\eta\le L$，得
$$
 \begin{aligned}
    T(Dw,Dw)
       &\le K(Dw,Dw)+
               C\tau^{-1/2}\sqrt{S(Ew,Ew)K(Ew,Ew)}\\
       &\le C\mathcal K_\delta(w,w)+C\delta^c K(Ew,Ew)
                 +C\delta^{-c}\tau^{-1} S(Ew,Ew) .
 \end{aligned}
$$
第一行还用了 $S,K$ 逐项非负。取 $0<c<\min(a,b_0/2)$，置
$$
         \Lambda=C_1\left(W^{\mathsf T}\mathcal K_\delta W
                     +\delta^c\Lambda_0+
                     \delta^{-c}\tau^{-1} W^{\mathsf T} E S E W\right).
$$
三项均半正定且逐项非负。由 (5)、(6)、(8) 及 $\tau\le\delta$ 得到 (1)–(2)，其中 $c_0$ 还可取 $1-\rho/3$。整个比较不要求带实场的磁核在盒界附近有逐点差分估计。
