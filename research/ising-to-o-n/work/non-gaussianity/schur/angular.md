# 多质量对初始角图二点矩阵行范数的要求

**研究推导，待复核。** 在三、四分量下，用[初始角图投影](../overlap/project.md)处理[薄带删圈](depletion.md)。只测一次最初的平方振幅，不进行任何删圈或同图多桥试验。即使初始磁窗是体窗，所需的行范数也可由一枚真面源的比较导出。

## 结论

三维最近邻铁磁单位球面、零场，$N=3,4$，偶周期磁化率端点 $\beta_*$，先取该温度的偶周期热力学极限。假设 W，沿[宽二荷纪录](../tensor/apply.md#结论)的共同子列，$3/2<\rho<2$。假设所得普通核 $G$ 的 Yukawa 谱有两种或更多质量。记
$$
   b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle,\qquad
   x=\limsup_R\log_R X_R,
   \qquad z=s^1+\mathrm i s^2 .
$$
在有限偶周期图上取平方振幅 $a_i=|z_i|^2$ 的初始边缘 $\rho_{\mathbf1}$，令
$G^a(i,j)=\mathbb E[z_i\bar z_j\mid a]$。它是含实际振幅的条件 XY 二点。

给定 $1\le p<7/4$，在最大范数盒 $Q_L$ 定义
$$
 \begin{aligned}
   Z_{p,L}(a)&=1+\max_{i\in Q_L}
        \left(\sum_{j\in Q_L} G^a(i,j)^p\right)^{1/p},\\
   \gamma_p&=2-2/p+(3-5/p)_+,\qquad
   \delta_p=\frac{3-3\gamma_p}7
      =\begin{cases}
         (6/p-3)/7,&1\le p\le5/3,\\
         3/p-12/7,&5/3\le p<7/4 .
        \end{cases}
 \end{aligned}
$$
可取 $L=\lceil R^3\rceil$，或任意随 $R$ 变化、满足 $L/R\to\infty$ 和 $R^{8/3}b_{\lfloor L/4\rfloor}\to0$ 的整数列。则
$$
   \boxed{\qquad
       \liminf_R\liminf_{\rm vol}
             R^{-7\delta_p}\mathbb E_{\rho_{\mathbf1}} Z_{p,L}^7
                     >0 .
   \qquad}                                                         \tag{1}
$$
特别取 $p=5/3$，七阶矩须至少按 $R^{3/5}$ 增长。还可取 $L=\lceil R^u\rceil$，$u>\max(1,8/[3(3-x)])$，因为 $b_l\lesssim g_l\lesssim X_l/l^3$，$g_l=\langle z_0\bar z_{le_1}\rangle$。第一项使用[同号源负相关](../reconnect/pin.md#钉点后的同号源)。

若 $x<9/7$，则可选 $p$ 满足 $3/(3-x)<p<7/4$，原图的确定二点每行的 $\ell^p$ 范数一致有界，而初始角图仍须满足 (1)。还可用一个固定位置的高阶矩检验。对于上述 $L=\lceil R^u\rceil$ 及 $m\ge7$，
$$
   \liminf_R\liminf_{\rm vol}
       R^{-\delta_p+3u/m}
       \left\|1+\left(\sum_{j\in Q_{2L}}G^a(0,j)^p\right)^{1/p}
                   \right\|_{L^m(\rho_{\mathbf1})}>0,              \tag{2}
$$
由平移不变及最大值的 $m$ 次幂至多为各项 $m$ 次幂之和即得。这里对 $m$ 可取任意大的**固定**值。

## 用体窗和一份固定的小相对厚度

仍取[镜面法向薄带](strip.md#结论)的 $P,S,T$ 和 $f,\theta f,h$，但现在令 $f$ 是在高度 $R/4$ 附近、相对宽度 $\epsilon>0$ 的一份确定平滑概率平均，各层用同一切向窗和同一 $1/\sqrt{g_R}$。可用连续非负光滑密度按格点归一。先选充分小而固定的 $\epsilon$。再选 $d=\lfloor\eta R\rfloor$，$\eta>0$ 充分小且固定，$T=A/d$，$A,M$ 充分大且固定。则有 $c_0>0$ 使
$$
  \begin{aligned}
   \liminf_R\liminf_{\rm vol}
     [F(V^{\mathbf1},T)-V_T^S(h,h)]&\ge c_0 ,\\
   V^{\mathbf1}(h,h)&\lesssim1,\qquad
   |h|_2^2\lesssim R^{-1},\qquad T\asymp R^{-1}.
  \end{aligned}                                                     \tag{3}
$$
$F$ 按[有限剂量恒等式](depletion.md#有限剂量的恒等式)。说明取限次序。对 $d\to\infty$、$d/R\to0$ 的任意列，原来单层源的带内预测方差极限为 $4\mathcal L$。给定任一正容差，对所有充分小固定 $\eta$，按 $\lfloor\eta R\rfloor$ 取时的上极限也至多 $4\mathcal L$ 加该容差，否则从每个 $\eta\downarrow0$ 取充分大的 $R$ 即矛盾。用 $\epsilon$ 平滑磁窗在原协方差范数下的误差在先格距后 $\epsilon\downarrow0$ 时趋零，由[薄面两端](../replica/roughend.md#结论)或直接用 $\rho<2$ 的小球行和。线性投影是收缩，同侧硬命中下界在平滑后用[软面钟 (5)](../onset/gap.md#硬命中至少收回线性预测)，下界是平滑源在极限真面的线性预测，同样连续。真实带的 $O(e^{-cA}+1/M)$ 误差对小 $\epsilon,\eta$ 不变，只须原窗仍在带外。因此由 $\mathcal B>\mathcal L$ 和[薄带 (2) 的证明](strip.md#真实带的衰减)得到首式。普通增长给 $R^3 g_R\asymp X_R\gtrsim R$，故平滑后的点权平方和有第二行的上界。可用充分大有限体积，常数不依赖这些体积。

## 先限制求导位置

用[逐图删圈](depletion.md)的 $q(s)$，$P$ 在下文是向 $S$ 的限制映射。对 $x\in S$ 分别读一条 $x\to x$ 根闭迹 $\sigma$，记 $E$ 为步列没有离开 $Q_{\lfloor L/2\rfloor}$ 的事件。令 $J_E(q)$ 是[同次跳差矩阵](depletion.md#多质量要求多少平方跳差)中各根积分都限于 $E$ 后的量。取 $D=Q_{\lceil C_M R\rceil}$，足够覆盖 $S$ 及 $h$。给定 $q$，有
$$
     \boxed{\quad
        J_E(q)(b,b)\lesssim R^{3\gamma_p}|b|_2^2
                       \mathbb E_{\rho_q} Z_{p,L}(a)^7
                 \qquad(\operatorname{supp} b\subset D).
      \quad}                                                       \tag{4}
$$
$a$ 现在是 $q$ 图的条件角振幅。这里任意有号列 $b$ 可以依赖 $q$。

事实上先把每份绝对径向导数只在 $Q_{\lfloor L/2\rfloor}$ 内累加，再放开步列限制。按[初始角图 (1)、(3) 及算子界的证明](../overlap/project.md#算子范数)，只需估该文的正矩阵
$$
       \sum_{x\in S}\sum_{i,k\in Q_{\lfloor L/2\rfloor}}
                    R^a_{xik} M_i^a P^*P M_k^a
$$
在 $D$ 上的算子范数。这里的具体上盖有
$$
       R^a_{xik}\le C G^a(i,k) G^a(x,i)G^a(x,k),
       \qquad M_i^a(j,l)\le 2 G^{a^{i\uparrow}}(i,j)
                                    G^{a^{i\uparrow}}(i,l),
$$
$a^{i\uparrow}$ 把 $i$ 振幅补足，均用[同号二腿比较](../reconnect/pin.md#钉点后的同号源)。

取 $Q_L$ 中的邻接矩阵 $B$，$C$ 为充分大的模型常数，置
$$
              W=C(I+B)(I+G^a_{Q_L,Q_L})(I+B).
$$
则 $W$ 非负对称，行 $\ell^p$ 范数至多 $C' Z_{p,L}(a)$，并且 $G^{a^{i\uparrow}}(i,j)\le W_{ij}$ 对上段位置成立。确实 $i=j$ 时用对角一。其余情形在 $i\to j$ 的角桥上切去末次离开 $i$ 的一步，得到 $i\to i$ 根闭迹和一条由邻点 $u$ 出发、不碰 $i$ 的 $u\to j$ 桥。先读后一条，根闭迹随后可放开至全部，质量为一。未碰 $i$ 的桥把 $i$ 的振幅改回原值时，只有一颗星的配分比变化，至多付固定倍数。因此上界为 $C\sum_{u\sim i}G^a(u,j)$，即得所称支配。

令 $H=W P^*P W$，逐项乘积记作 $\circ$。先对 $x$ 及 $M_i^a P^*P M_k^a$ 中间的指标求和，各给 $H_{ik}$。于是上面的正矩阵在 $D$ 上逐项至多为
$$
          C\,[W (W\circ H\circ H) W]_{D,D}.                        \tag{5}
$$
以 $Z=Z_{p,L}(a)$ 简记。对 $1\le r\le p'$，用 $W:\ell^1\to\ell^p$ 及 $W:\ell^{p'}\to\ell^\infty$ 的插值，得
$$
          \|W\|_{r\to v}\lesssim Z,\qquad
                 1/v=1/r+1/p-1.
$$
故 $\|W_{D,*}\|_{2\to2}\lesssim Z|D|^{1-1/p}$。对每一列 $H e_i=W P^*P W e_i$，取 $v=2p'$，则 $1/r=3(1-1/p)/2$，给出
$$
           \|H e_i\|_{2p'}\lesssim
                Z^2 |S|^{(3-5/p)_+/2}.
$$
$p=1$ 时用 $W:\ell^\infty\to\ell^\infty$。Hölder 给中间矩阵 $W\circ H\circ H$ 每行的和至多 $C Z^5 |S|^{(3-5/p)_+}$，因对称也是算子上界。两端用 $W_{D,*}$ 的估计便得 (4)。特别，没有在 $L$ 尺度支付格点个数的幂。

## 先停在磁窗方差过大处

沿[有限剂量的恒等式 (1)](depletion.md#有限剂量的恒等式)取 $u(s)=T-s$，记 $U_s=V^{q_s}(h,h)$。对大常数 $K$，设 $\tau$ 为首次有 $U_s>K$ 的时刻与 $T$ 之小者。$U_s$ 和相应单轴四阶矩都是非负上鞅，由[时间衰减 (6)](../traceaxis/active.md#时间衰减)对一条和两条指定配对桥即得，使用 $h\ge0$。故
$$
           \Pr(\tau<T)\lesssim 1/K,\qquad
           \mathbb E U_\tau^2\lesssim1 .
$$
对第二式先用条件 Jensen 上控为单轴四阶，再用停时及原图矩界。在 (1) 的推导中只积分至 $\tau$，初值不变，终值从 $U_T$ 换为 $F(V^{q_\tau},u(\tau))$，它在 $\tau<T$ 时至多 $U_\tau$。记单跳扣项
$$
       W_\sigma=|P\Delta V b|^2_{(u^{-1}I+PV'P^*)^{-1}} ,
$$
其中 $V=V^{q_s}$，$V'=V^{q_s-T^\sigma}$，$b$ 是该文的跳前最优残差列。舍去一访的非负余量并用 (3)，得
$$
       c_0/2\le C/\sqrt K
          +\alpha\int_0^T\mathbb E\left[
            \mathbf1_{s<\tau}\sum_{x\in S}
                     \int W_\sigma\,d\mu^{q_s}_{xx}\right]ds          \tag{6}
$$
对充分大的尺度与体积成立。以下先选 $K$ 使第一项至多 $c_0/4$。在 $s<\tau$ 上，$|b|_2^2\le 2|h|_2^2+2u U_s\lesssim_K R^{-1}$。

令 $Z_*=\|Z_{p,L}\|_{L^7(\rho_{\mathbf1})}$。对于 $E$，$W_\sigma\le u |P\Delta V b|^2$。按 (4) 及[双组删圈的耦合](../overlap/project.md#多次删圈)，对递增的 $Z_{p,L}$ 有 $\mathbb E\mathbb E_{\rho_{q_s}}Z_{p,L}^7\le Z_*^7$，因为已减去部分时间的角振幅逐项不超过初始角振幅。故 (6) 的近圈部分至多
$$
                C_K T^2 R^{3\gamma_p-1} Z_*^7
                      \le C'_K (Z_*/R^{\delta_p})^7 .             \tag{7}
$$

## 离开大盒的一跳

对每个根 $x\in S$，由[时间衰减](../traceaxis/active.md#时间衰减)有
$$
           \mathbb E\mu^{q_s}_{xx}(E^c)
            \le \mu^{\mathbf1}_{xx}(E^c)
            \lesssim b_{\lfloor L/4\rfloor}=:\ell .
$$
末步按离 $x$ 距离 $\lfloor L/4\rfloor$ 的六面，用[根闭迹的二荷上界 (4)](../../continuity/real-wick.md#反射图和二阶球谐)及轴向单调性，固定 $R,L$ 后取充分大周期图。取 $L/R\to\infty$ 保证这些面围住的盒在 $Q_{\lfloor L/2\rfloor}$ 中。

在 $s<\tau$ 上不必按路径对 $V$ 求导。由线性投影收缩及最优系数，
$$
          W_\sigma\le 2 V'(b,b)+2u |PVb|^2
                         \le 2 V'(b,b)+2K .
$$
按[分色公式 (2)](../traceaxis/color.md#一份公共的底层测度)，在一次这样的根闭迹以后给 $V'$ 取余图的条件角振幅平均，相当于先从 $\rho_{q_s}$ 取 $a$，再在角图中读同一根闭迹，末图读 $G^{a-T^\sigma}$。对带号的 $b$ 先用 $|b|$，即可按圆周 Ginibre 上控为 $G^a(|b|,|b|)$，它由 (5) 之前的行范数界或直接对 $G^a_{D,D}$ 用行和估计，至多
$$
                    C_K R^{2-3/p} Z_{p,L}(a).
$$
对 $E^c$ 上这项积分用 Hölder。所积测度的质量至多 $C\ell$，$Z_{p,L}^7$ 的积分至多 $Z_*^7$，因为角根总质量至多一，再用双组删圈的耦合即可。故 (6) 的远圈部分至多
$$
    C_K T |S|\left(\ell +R^{2-3/p} Z_*\ell^{6/7}\right)
       \le C'_K\left( R^2\ell + (Z_*/R^{\delta_p})
                                        (R^{8/3}\ell)^{6/7}\right).  \tag{8}
$$
末式用 $4-3/p+\delta_p\le16/7$。现在 (6)–(8) 和 $R^{8/3}\ell\to0$ 给出 (1)。

若只要 $p=5/3$，中间矩阵只用 $W:\ell^{5/3}\to\ell^5$，其行和不含 $|S|$ 的因子。以上推导没有给出初始角图的行范数上界，故 (1) 是多质量分支的必要条件。
