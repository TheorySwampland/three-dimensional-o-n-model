# 正平台上任意带号源的局部 Coulomb 扣除

**研究定理，推导待复核。** 固定原 GG 物理质量参数 $t$，[物理平台半宽](../current/width.md#结论) $h=h_*(t)>0$。写 $C=c_e^2$，$\beta_0=1/(2C)$，
$$
      A_T(v)=T^2 A(t,v/T^2)=\beta_0 T^{-2}|v|^2+J_T(v).
$$
这对应[真磁通点阵](../current/transport.md#结论)在长度 $TL$ 观察、速度取 $TL^3$ 的稀释。由[恒源平台为球](../current/large.md#结论)，$A_T(v)\ge h|v|$，$A_T(v)\to h|v|$ 局部一致。以下不限制源内部的浓度，不要求每处聚簇只有一种符号。

## 结论

$\rho_T$ 为紧支中性实测度，支撑留在共同紧集，总变差有界，弱星趋于 $\rho$，每份属于 $\dot H^{-1}(\mathbb R^3)$。取任一非负光滑径向单位质量核 $\xi$ 支在单位球，$\xi_d(x)=d^{-3}\xi(x/d)$，置
$$
  g(x)=\frac{x}{4\pi|x|^3},\qquad u_T=g*\rho_T,\qquad
  a_T=(g-\xi_{1/T}*g)*\rho_T,\qquad
  D_T=\int_{\mathbb R^3} A_T(a_T).
$$
这是全空间中 $\operatorname{div}u_T=\rho_T$ 的 Coulomb 场，$a_T$ 只读距源 $1/T$ 以内的部分。所扣除的 $D_T$ 是确定函数，允许无界。

则在强缓增分布拓扑下有共同紧性的变分收敛
$$
   \boxed{\qquad
      \left.\bigg(\int A_T(v)-D_T\bigg)\right|_{\operatorname{div}v=\rho_T}
       \xrightarrow{\ \Gamma\ }
          \left.h\|v\|_{\rm TV}\right|_{\operatorname{div}v=\rho}.
   \qquad}                                                         \tag{1}
$$
左边取可积且平方可积的场，右边取有限向量测度，其余置正无穷。可同时减去任意实 Schwartz 窗 $v(F)$，要求[闭路读数](window.md#实窗半径的闭路读法) $r(F)<h$。另有极值式
$$
   \lim_{T\to\infty}\left[
      \inf_{\operatorname{div}v=\rho_T}
           \left(\int A_T(v)-v(F)\right)-D_T\right]
        =\begin{cases}
           D_F(\rho),&r(F)\le h,\\
           -\infty,&r(F)>h .
         \end{cases}                                               \tag{2}
$$
$D_F(\rho)$ 是 $\rho^+$ 至 $\rho^-$ 的耦合对[有向距离](window.md#实窗半径的闭路读法) $D_{h,F}$ 的最小总费用，允许负值。特别 $D_0(\rho)=h W_1(\rho^+,\rho^-)$。

记 $e_T=T^{-2}\|\rho_T\|_{\dot H^{-1}}^2=T^{-2}\|u_T\|_2^2$，则
$$
               D_T=\beta_0 e_T+
                      O\left(T^{-1}+\sqrt{e_T/T}\right).            \tag{3}
$$
若 $e_T\to e<\infty$，未扣除的极限费用只需在 (1) 右边加 $\beta_0 e$。$e_T\to\infty$ 时 (3) 给出首项，保留原 $D_T$ 则 (1)、(2) 仍有绝对精度。特别不同的核选择改变 $D_T$ 仅为 $o(1)$，由 (2) 取零窗即可。

## 移走源的短距部分

置 $\bar\rho_T=\xi_{1/T}*\rho_T$、$\bar u_T=\xi_{1/T}*u_T$。径向核保持球外 Newton 场，故
$$
         \|a_T\|_1\le C_1/T,\qquad \|\bar u_T\|_\infty\le C_1T^2,
                 \qquad \|\bar u_T\|_2^2\le C_1 T .
$$
这是直接用 $g-\xi_{1/T}*g$ 的一范数和 $\xi_{1/T}*g$ 的上确界及二范数。$a_T$ 是平方可积梯度。写 $v=a_T+w$，则 $\operatorname{div}w=\bar\rho_T$，$w-\bar u_T$ 与 $a_T$ 正交。特别
$$
                      |\langle a_T,w\rangle|
                   =|\langle a_T,\bar u_T\rangle|\le C_2 T .
$$
以上常数只用总变差、核及模型参数。于是 $\|a_T\|_2^2=\|u_T\|_2^2+O(T)$。由[大磁密度余项 (1)](../localcost/growth.md#结论)，
$$
      0\le\int J_T(a_T)
             \le C_3\left(\|a_T\|_1+
                              T^{-1}\|a_T\|_1^{1/2}\|a_T\|_2\right),
$$
得到 (3)。

更重要的是混合差。由于 $J_T(0)=0$，在[余项的斜率界](../localcost/growth.md#余项的斜率)中两次交换角色，得
$$
 \begin{aligned}
    |J_T(a+w)-J_T(a)-J_T(w)|
       &\le C_4\min(|a|,|w|)
                          \big(1+T^{-1}\sqrt{|a|}+T^{-1}\sqrt{|w|}\big)\\
       &\le C_5\big(|a|+T^{-1}\sqrt{|a|}\,|w|\big).
 \end{aligned}
$$
令 $M>2h/\beta_0$ 固定。若 $|w|\le M T^2$，首行直接至多 $C_M|a|$，依 $|a|\le |w|$ 与否分开即可。其余处用第二行，配合 $A_T(w)-h|w|\ge\beta_0|w|^2/(2T^2)$，得到
$$
 \boxed{\quad
  \left|\int A_T(a_T+w)-D_T-\int A_T(w)\right|
         \le C_6\left(T^{-1}+T^{-1/2}
                 \left[\int(A_T(w)-h|w|)\right]^{1/2}\right).
 \quad}                                                             \tag{4}
$$
右边没有短距 Coulomb 场的二范数。这里保留了能与临界偏置相抵的线性项。

## 恢复指定测度

由 (4) 及 $A_T\ge h|\cdot|$ 有共同总变差界和 (1) 的下极限。严格内区的 $F$ 可加紧支梯度使 $\|F\|_\infty<h$，梯度读数由散度确定而收敛，故有相同结论。总变差球按[一般紧性](spine.md#共同紧性与下界)在强缓增分布中紧。

给定有限向量测度 $v$、$\operatorname{div}v=\rho$，先取小而固定的 $\eta>0$，作
$$
          w_T=\xi_\eta*v+r_{\eta,T}
                          +\bar u_T-\xi_\eta*\bar u_T,
           \qquad
          \operatorname{div}r_{\eta,T}=\xi_\eta*(\bar\rho_T-\rho).
$$
$r_{\eta,T}$ 可取在固定盒内，固定 $\eta$ 时一致趋零。右边光滑紧支零积分且一致趋零，逐坐标减去该方向积分乘一份固定单位积分函数，再沿该方向积分即可，见[逐盒散度解](../thermal/through.md#有给定跳跃的试流)。末两项之差的一范数为 $O(\eta)$，二范数为 $O(\sqrt T)$。故
$$
            \operatorname{div}w_T=\bar\rho_T,\qquad
            \|w_T\|_1\le\|v\|_{\rm TV}+O(\eta)+o_{\eta}(1),
                       \qquad T^{-2}\|w_T\|_2^2=o_{\eta}(1)
$$
其中 $o_\eta(1)$ 表固定 $\eta$ 后 $T\to\infty$。对任意 $\epsilon>0$，由原点斜率和大密度二次界，
$$
               A_T(z)\le(h+\epsilon)|z|+C_\epsilon T^{-2}|z|^2.
$$
先送 $T$，再送 $\eta,\epsilon$ 至零，作对角选择。$w_T+a_T$ 有要求的散度，趋于 $v$，且由 (4) 有上极限界，证得 (1)。

## 边界偏置

$r(F)\le h$ 时有
$$
    \min_{\pi\in\Pi(\rho^+,\rho^-)}\int D_{h,F}\,d\pi
     =\inf_{\operatorname{div}v=\rho}
                       (h\|v\|_{\rm TV}-v(F))
     =\sup_{\psi(x)-\psi(y)\le D_{h,F}(x,y)}\rho(\psi).             \tag{5}
$$
中项用有限向量测度。有限原子情形见[两端定标](route.md#运输和定标)。一般紧支情形，把正负边缘按相同网格量化，各端移动距离至多 $\delta$，若两符号到同一格点可按零代价消去，也可原样保留。由 $D_{h,F}$ 在每个变量都有 Lipschitz 常数 $h+\|F\|_\infty$，左端误差至多 $C\delta\|\rho\|_{\rm TV}$，用任一耦合推前，及按每格边缘分配回去即可。右端有共同 Lipschitz 比较，中项加上各点移动的线段流，误差亦同阶。耦合极小值由紧性取得。

下界在 (4) 中将误差吸收进 $\int(A_T(w)-h|w|)$，损失 $O(1/T)$，利用 $a_T(F)=o(1)$，再用 (5) 的任一固定势对 $\bar\rho_T$ 读数。送 $T$ 后优化即得 (2) 的下界。上界直接用 (1) 的上逼近及 (5)。$r(F)>h$ 时可添任意多份盈利闭路，故仍由该上逼近得到发散结论。
