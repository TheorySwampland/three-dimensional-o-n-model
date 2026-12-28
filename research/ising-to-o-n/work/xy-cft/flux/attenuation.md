# 一串分离的删弱盒使磁四荷的传递幂严格增大

**原格研究推导，待复核。** 取[局部删弱 (1)–(4)](dilution.md#结论)的条件。$\mathcal H$ 为磁空间，$\mathcal K$ 为完整物理空间。$L=L_4$ 是 $\mathcal H$ 上内部旋转权四的最低能量。以下估计在同一聚点及同一格长列上使用，不要求删弱后的图有伸缩极限。

## 几何

内部权四在**完整**空间内也只有一条底线 $Y_4$，能量 $L$，且其余能量至少为 $L+\zeta$，某个 $\zeta>0$。这由[磁荷单重](../oddgain/positive.md)、[混合能量界](offset.md#结论)和[热迹](../copy/purity.md)得到。只需混合能量的弱不等式。取 $Y_4$ 的单位二点定标。记
$$
             c_4=\langle Y_{-4}(\infty)\varepsilon(n)Y_4(0)\rangle
                   >0,\quad |n|=1 ,
$$
用[磁单态的严格正号](../oddgain/positive.md)。

给 $l>0$，在 $Q_l$ 放精确内部权四的读数 $U$，以 $m_l(U)$ 为费用。取 $\theta=1/100$。在中心 $16l e_3$、半宽 $\theta l$ 处放上述局部图的归一密度 $B_l^{(k)}$，参数为同一 $\lambda$。以 $\sigma>256$ 为固定充分大倍率。一步将 $U B_l^{(k)}$ 传到 $Q_{\sigma l}$。读的是临界图上的乘积，按[真壁估计](buffer.md#费用与合并)传递。

## 用同一底线读出主项与余量

令 $\alpha(U)$ 为与 $Y_{-4}(\infty)$ 配对的系数，即在 $\rho\gg l$ 的球面上取 $Y_4$ 分量乘 $\rho^L$，按外端约定必要时取共轭。于是
$$
      U=a\,l^L Y_4(0)+U_\perp,\qquad
       a=l^{-L}\alpha(U),\qquad H=m_l(U_\perp).
$$
有 $|a|+H\asymp m_l(U)$。如同[单态制备](dilution.md#一只洞)，可用四枚同号腿的互离正小窗作 $Y_4$ 的制备。其首系数由[同号团的正投影](../surface/positive.md)严格为正，四腿都乘缩小尺度的 $\Delta$ 次幂后有定比壁上盖，除以首系数后的余量按真壁的 (2) 在每一固定正距趋零。点制备均可先取壁预测，这个分解因此可当作壁读数的等式。$\alpha$ 不依赖读数已经传到哪一只更大同心壁。

用 $a',H'$ 表按新半径 $\sigma l$ 拆分
$$
                            U'=\sigma^L U B_l^{(k)}
$$
所得系数。若 $B_l^{(k)}$ 换为一，则 $a'=a$，$H'\le C\sigma^{-\zeta}H$，由[高带余量 (2)](buffer.md#费用与合并)得到。选定 $\sigma$ 使这个常数至多 $1/4$。

在实际盒中，写 $\delta=\lambda\Lambda^{-k}$，取 $k$ 充分大使 $\delta^\eta\le\lambda$。则有
$$
 \begin{aligned}
          a' &= (1-\lambda g_{l,k})a+
                                 O_\sigma(\lambda^2|a|+\lambda H),\\
          H' &\le \tfrac14 H+C_\sigma\lambda(|a|+H),\\
          g_{l,k}
             &= c_4\,(\theta l)^e\,m^{-k}
                           \sum_{i=1}^{m^k} c_i |z_i|^{-e}
                                      \asymp 1 .
 \end{aligned}                                                       \tag{1}
$$
确实 $B_l^{(k)}-1$ 在所用小盒的费用为 $O(\lambda)$，在 $U_\perp$ 上直接按[分盒乘积 (1)](buffer.md#费用与合并)。在 $a$ 项上用[首项 (3)](dilution.md#结论)，余项按同一乘积给 $O_\sigma(\lambda^2|a|)$。只余每枚 $\varepsilon(z_i)Y_4(0)$ 的底投影，此项正是三点值 $c_4 |z_i|^{-e}$。所有 $z_i$ 都在远离零的同一比例窗，$c_i$ 有共同正上下界。$H'$ 直接用余量投影的有界性，常数只在固定 $\sigma$ 后使用。

先固定 $\omega>0$ 充分小使 $\omega C_\sigma$ 小于 $g_{l,k}$ 共同下界的四分之一。再固定 $\lambda>0$ 充分小。由 (1) 可取 $c>0$，使
$$
         \boxed{\qquad |a'|+\omega H'
                     \le(1-c\lambda)(|a|+\omega H) .
              \qquad}                                              \tag{2}
$$
$\lambda,c,\sigma$ 不依赖于步数、大盒起始尺度和充分大的 $k$。

## 两端固定的权四磁窗

取[任意删弱的比较 (1)](weaken.md#结论)中固定的几何常数 $B>8$，体窗 $M_t,M_1$ 及单荷测试 $F$。以 $l_0=16Bt$ 起步，$l_j=\sigma^j l_0$，取 $N$ 最大使 $l_N\le 1/(128B)$。只需 $t$ 充分小。对 $0\le j<N$ 叠加上述小盒，所改的边全部严格位于允许中带，八倍小盒互离。用 $P_{k,t}$ 表所得删弱图。其归一因子满足
$$
                P\!\left[\prod_{j<N} B_{l_j}^{(k)}\right]\ge1 .
                                                                    \tag{3}
$$
在每份有限原格上，$\log Z$ 对任意两边参数混合二阶导非负，由 Ginibre 或上述[两层半和差](ordered.md#有序图的同步式)。对各处同时减小的强度积分，依次合并即给 (3)，再取自由穷竭。

初端 $U=M_t^4$ 在 $l_0$ 壁的 $m$ 有共同上界，由[自由盒磁配对](../../os/cluster.md)。迭代 (2) 完毕，撤 $\sigma^{NL}$，在 $l_N$ 壁上的费用至多为 $C\sigma^{-NL}(1-c\lambda)^N$。中途作壁预测不改与后续各步的乘积期望。末端 $\overline M_1^{\,4}$ 始终在 $4l_N$ 之外，先切 $4l_N$ 盒，外部自由图上的绝对一阶仍由配对上盖。由 (3)，
$$
 \boxed{\qquad
        0\le \lim P_{k,t}[M_t^4\overline M_1^{\,4}]
                           \le C t^{L+\xi},\qquad
        \xi=-\log(1-c\lambda)/\log\sigma>0 .
         \qquad}                                                   \tag{4}
$$
左边用零场铁磁图同号系数非负。$N$ 在每一轮是固定的，乘性估计按取完原格极限的费用使用，故没有随格距增长的谱近似阶数。这里没有要求四荷底能在整条实际伸缩轴上相同。
