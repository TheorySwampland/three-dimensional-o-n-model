# 用已经可见的二荷增强高荷下界

**研究推导，待复核。** 取[实场后的高荷下界](dilution.md#有限图结论)的有限零场铁磁球面图、$N\ge2$、非负实窗 $f,w$ 和记号 $z,L>0,V_f$。置
$$
  R_j=\frac{\pi[z_f^j\bar z_w^j]}{j! L^j},\qquad
  D_j=V_w-\frac{\pi[z_f^j z_w\bar z_w^{j+1}]}
                         {(j+1)\pi[z_f^j\bar z_w^j]},\qquad
       R=R_2,\quad D=D_1 .
$$
$D_j$ 是以 $j$ 根指定腿作背景后，单侧 $w$ 源在原点的对数斜率损失。以下将真实二荷 $R$ 和它自身的损失 $D_2$ 同时带到更高荷，而不是只用一次磁化。

## 结论

设 $a=\lfloor p^2/4\rfloor,\ b=\lfloor (p-1)^2/4\rfloor,\ \epsilon=p\bmod2$，$p\ge2$。则
$$
 \boxed{\begin{aligned}
   D&\le D_2\le 2\min\!\left(\frac D R,\sqrt{V_wD_{w|w}}\right),\\
    R_p&\gtrsim_p R^{a+\epsilon/2}
                           (1+V_f D_2/L^2)^{-b}.
       \end{aligned}}                                                \tag{1}
$$
这里 $D_{w|w}=V_w-\pi|z_w|^4/(2V_w)$。在 $N\le4$ 时，可把第二行 $a+\epsilon/2$ 换为 $a$。尤其
$$
       R_3\gtrsim R^{5/2}(1+V_fD_2/L^2)^{-1},\qquad
       R_4\gtrsim R^4(1+V_fD_2/L^2)^{-2}.
$$
低维的第一项可用 $R^2$。另有 $R_4\gtrsim R_3^2(1+V_fD_3/L^2)^{-1}$，见文末。

## 同号导数比

令 $P_j(u)=\pi[z_f^j\exp(u z_w+\bar z_w)]$。对 $u\ge0$，
$$
       \frac{\pi_u z_f^j}{u^{j/2}}
         =\frac{P_j(u)}{P_0(u)}
         =\prod_{k=1}^j\frac{P_k(u)}{P_{k-1}(u)}
         \ge\frac{L^jR_j}{(1+u D_j)^j},
                                                                    \tag{2}
$$
$\pi_u$ 用真实场 $2\sqrt u X_w$，左端在零处取极限。事实上在[单侧稳定逼近](../../continuity/cone-source.md#平面荷的逼近系数)中，各相邻商是固定 $k-1$ 枚正腿后新增正腿的对数导数，除以零点处的值后都有
$\int (1+u t)^{-1}\,d\mu_k(t)$ 的形式，$\mu_k$ 是非负半轴上的概率。可先在多项式上用[交错及非负留数](../traceaxis/exchange.md#全部负腿取真实终点窗)，实轴无根部分只留常数，因商非负且在正轴不增。其在零处的负斜率趋于 $D_k-D_{k-1}$，约定 $D_0=0$，故各增量非负。Jensen 后取极限，得 (2)。同理左边至多 $L^j R_j$。每次交错后的最大倒根不超过初始最大倒根，后者至多 $\sqrt{V_wD_{w|w}}$，故 $D_j\le j\sqrt{V_wD_{w|w}}$。

给出只用 $D$ 的另一界。令 $F(u,v)=\log\pi\exp(u z_w+v z_f+\bar z_w)$，则
$$
       P_2/P_0=F_v^2+F_{vv}\quad (v=0),\qquad
       F_v(0,0)=L,\quad F_{uv}(0,0)=-LD.
$$
由[同号三阶符号 (3)](../frame/slope.md#一元留数的两次用法)有 $F_{uvv}\ge0$。在原点取一次导数得到 $L^2 R D_2\le 2L^2D$。这完成 (1) 第一行。

## 平衡分拆

加真实场后给定角平面以外的坐标。如[双角比较 (2)](dilution.md#固定半径后逐次应用双角比较)，用 $h_j=\widehat\pi_u z_f^j,\ v=\widehat\pi_u |z_f|^2$ 记条件角矩。对 $l\ge k\ge1$，
$$
   (h_l h_k)^2\le h_{l+k}\widehat\pi_u[z_f^l\bar z_f^k]
                 \lesssim_{l,k} h_{l+k} h_{l-k}\,v^k .               \tag{3}
$$
首式在 $l$ 枚和 $k$ 枚真实位置间用双角 Cauchy 后按位置求和。次式把共同定角点看作普通角点，补 $l-k$ 枚负腿，与真空作[共同交换](../../xy-cft/endpoint/groups.md#共同交换)，指定全部 $k$ 枚负 $f$ 腿。移出的表给 $\widehat\pi_u |z_f|^{2k}\le k! v^k$，用同号导数比即可，余表是 $h_{l-k}$。

有 $h_2\le h_1^2$，由固定负场源后的正端 Rayleigh；此处两场源均为 $\sqrt u w$。对 $p\ge2$，(3) 递推给出
$$
              h_p\gtrsim_p h_2^a h_1^\epsilon v^{-b}.               \tag{4}
$$
对偶数 $p=2m$，在 (3) 中取 $k=2,\ l=2m-2$，得
$$
         \frac{h_{2m}}{h_{2m-2}}
                    \gtrsim_m \frac{h_2^2}{v^2}
                                     \frac{h_{2m-2}}{h_{2m-4}} .
$$
沿偶数递推商再连乘，即 $h_{2m}\gtrsim_m h_2^{m^2}v^{-m(m-1)}$。对奇数 $p=2k+1$ 取 $l=k+1$，归纳使用已知的所有偶数项及较小的奇数项，由 $p=1$ 的恒等式起步。两份 $h_2$ 指数之和乘二为 $k(k+1)$，两份 $v$ 指数之和乘二再加 $k$ 为 $k^2$，两份较小项中恰有一份含 $h_1$，平方后除掉一枚仍余一枚。零分母情形只须考虑 $h_1>0$，其余右侧按零计。

因此 $h_p\gtrsim_p h_2^{a+\epsilon/2}v^{-b}$。用 $1+b\le a+\epsilon/2$ 和 Hölder，在真实加场分布上平均得
$$
                   \pi_u z_f^p
        \gtrsim_p (\pi_u z_f^2)^{a+\epsilon/2}
                                 (\pi_u|z_f|^2)^{-b}.
$$
对 $N=3,4$，角平面与其余至多两根轴满足[两块振幅的格条件](../../os/vector/cluster.md#振幅单调差与正链权)，把外场作为角面额外一枚定角点即可。$h_2,h_1$ 随平面振幅递增，由圆周 Ginibre 及实际半径可知。对奇数 $p$，用下列带权 Hölder。对任意 $u$，
$$
 \begin{aligned}
      \mathbb E[h_2^a h_1 v^{-b}]
       &\ge \frac{(\mathbb E[h_2 h_1])^a}
                       {(\mathbb E[h_1 v^{b/(a-1)}])^{a-1}}\\
       &\gtrsim_p
              \frac{(\pi_u z_f^2)^a\,\pi_u z_f}
                         {(V_f+uL^2)^b}.
 \end{aligned}
$$
确实分子用 FKG。分母在以 $h_1$ 加权的概率下用 Jensen，因 $b\le a-1$，并用
$$
           \mathbb E[h_1 v]\lesssim
                       \pi_u z_f\,(V_f+uL^2).
$$
这一点可由 $h_1 v\le \widehat\pi_u[X_f |z_f|^2]$ 及[有场指定跨线比较](../../../../phase-diagram/work/fieldpower/coefficient.md#结论)得到。前者把 $X_f$ 读作单点余弦，$|z_f|^2$ 读作两点差角余弦，使用 Ginibre。后者将 $X_f|z_f|^2$ 的三枚标签按实轴配对，要么全部去场，质量至多 $C(\pi_u z_f)^3$，要么有一对内连，质量至多 $C\pi_u z_f\,\pi_u Y_f^2$，用该文同窗 $p=1,q=2,d=1$。内连若为相同标签组内部的两枚，先重命名三枚标签。另有 $\pi_u Y_f^2\le\pi_u|z_f|^2\lesssim V_f+uL^2$，见[真实指数界](dilution.md#撤场和选取场强)。$N=2$ 时无需平均，直接使用 (4)。

最后取 $u=(D_2+L^2/V_f)^{-1}$，由 (2) 有 $\pi_u z_f\gtrsim\sqrt u L,\ \pi_u z_f^2\gtrsim u L^2 R$。用 $\pi_u|z_f|^2\lesssim V_f+u L^2$ 及 $\pi_u z_f^p\le u^{p/2} L^p R_p$，由于 $a+\epsilon/2-b=p/2$，即得所述界。

另在 (3) 用 $l=3,k=1$ 及 $h_2\le h_1^2$，有 $h_3^2\lesssim h_4 v$。对真实分布使用 Cauchy 后取 $u=(D_3+L^2/V_f)^{-1}$，由 (2) 即得文首所述 $R_4$ 与 $R_3$ 的比较。
