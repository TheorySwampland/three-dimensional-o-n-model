# 任意净二荷磁词的强首项

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$，假设按非零方差探针定标有非零全格距磁场极限。使用[真二荷全列](harmonic.md)和[有符号表的原格估计](group.md)。置 $g_r=G(re_1)$，$b_r=\sqrt{C(2\cdot0-2re_1)}$，$\kappa_r=b_r/g_r$。相应正规变化指数为 $-q,-D_2,-\alpha$，其中 $q=2\Delta$，$D_2=q+\alpha\le 3/2$。$Y$ 是真二荷极限，$\langle Y(x)\bar Y(y)\rangle=|x-y|^{-2D_2}$。

设 $T$ 是 $m+2$ 枚正腿及 $m$ 枚负腿组成的有序位置表，所有位置互异。$Z(T)$ 表相应普通磁场及共轭的乘积，$Q$ 类似，有 $n$ 枚负腿。下标尺度表示刚性平移、缩放所有位置，保留原符号。$F$ 在格上表示 $F(T,Q)=C(T-Q)$，连续场上表示 $\langle Z(T)\overline{Z(Q)}\rangle$。格点位置取整。

## 结论

有严格正的连续系数 $L(T)$，满足
$$
    L(x+\lambda O T)=\lambda^{\alpha-mq}L(T)
               \qquad (O\in O(3),\ \lambda>0).
$$
对 $m=0$，$L(T)=\sqrt{c_2}|t_1-t_2|^\alpha$，$c_2$ 为[两端强点裂常数](strong.md)。对每个固定反射面和一侧的 $x$，反射空间中有范数极限
$$
  \boxed{\quad
     \epsilon^{mq-\alpha} Z(x+\epsilon T)
                            \longrightarrow L(T)Y(x).
     \quad}                                                         \tag{1}
$$
特别在 $x\ne y$ 时，
$$
   \epsilon^{mq-\alpha}\delta^{nq-\alpha}
        F(x+\epsilon T,y+\delta Q)
      \longrightarrow L(T)L(Q)|x-y|^{-2D_2}
                       \qquad (\epsilon,\delta\downarrow0).
$$

还有原格同时极限。令 $r,h\to\infty$，$r,h=o(R)$，两内宽度独立变化。对固定 $v\ne0$，
$$
 \boxed{\begin{aligned}
  \frac{\kappa_r F(rT,2Rv)}{g_r^m b_R^2}
     &\longrightarrow L(T)|v|^{-2D_2},\\
  \frac{\kappa_r\kappa_h F(rT,Rv+hQ)}
                                      {g_r^m g_h^n b_R^2}
     &\longrightarrow L(T)L(Q)|v|^{-2D_2}.
 \end{aligned}}                                                      \tag{2}
$$
$2Rv$ 表示同一个格点的两枚正腿。全部极限对分离构形的紧集一致。不假设磁场的反演律。

## 用一对宏观普通腿检测首项

先设 $T$ 中所有位置都离原点有正距。取 $P=2\cdot0$，$Q_R$ 暂指任意一张外团表，外内距与 $R$ 同阶。按[中介和两团](group.md)选
$L_R\asymp b_R^2 g_h^n/\kappa_h$。设已有
$$
      F(P,Q_R)/L_R\to k,\qquad
      X_s(E):=\kappa_s F(s E,Q_R)/L_R
                          \to \sqrt{c_2}\,j(E) k,                  \tag{3}
$$
对于所有 $s\to\infty,s=o(R)$，后者在普通位置对 $E=(u,v)$ 上局部一致。$j(E)=|u-v|^\alpha$。首先只取 $Q_R=2R e_1$，$L_R=b_R^2$。这时 $k=1$，(3) 由[中间宽度的首项 (1)](mesoscopic.md#结论)成立。

定义
$$
     H_r(T)=F(P,rT)/(b_r g_r^{m+1}),\qquad
     D_r(T)=\frac{\kappa_r F(rT,Q_R)}{g_r^m L_R}.
$$
由[内团估计 (1)](group.md#净零的内团)及一二荷联合分离收敛，
$$
   H_r(T)\longrightarrow H(T)=\langle Y(0)\overline{Z(T)}\rangle>0 ,
                  \qquad D_r(T)\lesssim1 .
$$

记 $f$ 为各腿在独立分离小窗上的平滑概率密度，$\pi$ 是 $E$ 在 $\mathcal D=\{u,v\ne0,u\ne v\}$ 上的光滑紧支概率密度。用[有符号表内积 (3)](group.md#三个内积估计)的 $e,V_r,U_s$，即先按 $f,\pi$ 分别平均 $v_{rT},v_{s E}$，再分别除以 $g_r^{2m+2},g_s^2$，内积除以 $L_R$。从而
$$
   [e,V_r]=\int H_r(T)D_r(T)\,df(T),\qquad [V_r,V_r]\lesssim_f1 .
$$
置 $s=\lambda r$，先固定充分大的 $\lambda$，把中介表取为两枚普通腿 $sE$。有
$$
 \begin{aligned}
   [V_r,U_s]
      ={}&\iint H_r(T)
         \frac{\kappa_r F(rT,sE)}{g_r^m b_s g_s}
             X_s(E)\,df(T)d\pi(E)
                  +O_{f,\pi}(\sqrt{g_s/g_r}).
 \end{aligned}                                                       \tag{4}
$$
中间因子在送 $r\to\infty$ 后为
$$
              M_\lambda(T,E)=\lambda^{D_2+q} F(T,\lambda E).
$$
由[两团估计](word.md#两团上界)，$M_\lambda$ 一致有界。以下证明有唯一极限
$$
    \lim_{\lambda\to\infty} M_\lambda(T,E)
                           =\frac{L(T)}{\sqrt{c_2}}h(E) ,            \tag{5}
$$
其中 $h(E)$ 是[普通四点的单端系数](asymptotic.md)。本式与 (2) 同时导出，不要求任意磁词的先验展开。

## 相隔多壳的平均

记 $a=\int h(E)j(E)\,d\pi(E)>0$。有 $[e,e]\to k$，$[e,U_s]\to a k$。当 $s=\lambda r,s'=\lambda' r$，先送原格极限，再送固定倍率之比 $\lambda'/\lambda\to\infty$，则
$$
                           [U_s,U_{s'}]\to a^2 k .
$$
确实把 (4) 用在 $m=0$，第一因子趋于 $h/\sqrt{c_2}$，中间因子在放开比值后由[单端首项](asymptotic.md)趋于 $j(E)h(E')$，外因子用 (3)。这里各内积即使第一步只取聚值，所有聚值的上述误差上界也只依赖倍率之比，在大比值下都趋零。

因此对任意 $n$ 和 $\eta>0$，只要取 $n$ 个相邻倍率比充分大的固定 $\lambda_i$，就有
$$
       \limsup\left\|n^{-1}\sum_i U_{\lambda_i r}-a e\right\|^2
                                          \le C_\pi/n+\eta.         \tag{6}
$$
先回到 $k=1$ 的真二荷外端。设 $M_*$ 为 $M_\lambda$ 的任一局部一致聚点，$D$ 为 $D_r$ 的任一局部一致聚点。可在趋向 $M_*$ 的子列中选上述 $\lambda_i$，且使最小值也任意大。将 (6) 与 $V_r$ 配对，再用 (4)，依次送原格极限、间距及 $n$，得
$$
    a\int H(T) D(T)\,df(T)
       =\sqrt{c_2}\iint H(T) M_*(T,E) j(E)\,df(T)d\pi(E).              \tag{7}
$$
$H$ 严格正，$f,\pi$ 可在各自任意固定点附近收缩。故
$D(T)h(E)=\sqrt{c_2}M_*(T,E)$。因 $h$ 不恒零，$D$ 唯一，记为 $L$。$M_*$ 随之唯一。

说明所用的局部紧性。$D_r$ 的渐近等度连续性正是[逐腿差 (3)](word.md#正常化读数的连续性)。对 $M_\lambda$ 的 $T$ 变量同样成立，先固定 $\lambda$ 送格距再用同一界即可。对 $E$ 变量，移动一枚外腿时也用逐腿差，外团只有两枚正腿。比较表中先删一枚未动外腿及一枚内正腿，只余一枚外腿，归一化后上下可比且有一致平移模，见所引证明的单腿情形。差估计中包含两枚相近外腿的余项用[近对上界 (1)](word.md#两团上界)，此时将这对移动前后的位置各看成小外团，半径取位移，内团仍小于间距。于是每个固定紧集上有共同的渐近等度连续性，极限时不需逐位置选子列。

至此证明 (5) 及真二荷外端时 (2) 首式，任意 $v\ne0$ 用 (3) 的 $k=|v|^{-2D_2}$。对一般满足 (3) 的外端，(4)、(6) 的计算在 (7) 右边多一个因子 $k$，所以 $D_r(T)\to k L(T)$。不再需要重新选 $M_*$。若 $T$ 有一枚腿在原点，先把参考原点移动 $r$ 的固定倍数，保持它到各腿的距离与 $r$ 同阶。外端条件在下文的各次应用均对这种 $o(R)$ 平移不变。$L(T)$ 自身的平移、旋转不变性由 (5) 及 $E$ 变量的一致平移模得到，伸缩次数则直接由 (5) 和磁场伸缩律计算。

## 两次更换外端

先把 $Q_R$ 取为 $Rv+hB$，$B$ 为一对普通正腿，$h\to\infty$，$h/R\to0$，$L_R=b_R^2/\kappa_h$。由[两处中间宽度 (1)](mesoscopic.md#结论)，(3) 成立，$k=\sqrt{c_2}j(B)|v|^{-2D_2}$。所以 (2) 次式对任意 $T$ 和一对普通外腿成立。

再取一般 $Q_R=Rv+hQ$，$L_R=b_R^2 g_h^n/\kappa_h$。现在 (3) 第一项是 (2) 已证首式的端点互换，$k=L(Q)|v|^{-2D_2}$。第二项就是前段得到的一对普通腿版，同样把两端互换。于是得 (2) 的一般形式。所有应用均允许 $v$ 取紧集中的移动列，亦允许两团形状各自移动。证明中只用 $s/R\to0$，并不要求 $s/h$ 收敛。

系数不消失还有直接的格点证明。将 $T$ 任分为一对正腿 $B$ 与中性表 $N$。取 $A=rB-2Re_1$，由[双副本乘积下界](../../infrared/charged.md#证明)，
$$
    C(A+rN)C(A-rN)\ge C(A)^2 C(rN)^2 .
$$
由两团上界，左边第二因子至多 $C b_R^2 g_r^m/\kappa_r$。右边的 $C(A)$ 由[两枚正腿的中间宽度首项](mesoscopic.md#结论)至少为 $c b_R^2/\kappa_r$，而 $C(rN)\gtrsim g_r^m$ 见[净零表的下界](word.md#正常化读数的连续性)。约去相同因子，(2) 给出 $L(T)>0$。

最后给独立的两列 $\epsilon,\delta\to0$，对各固定比值先取 $r=\lfloor R\epsilon\rfloor, h=\lfloor R\delta\rfloor$ 并送 $R\to\infty$。(2) 第二式的左边此时由普通磁矩收敛及正规变化趋于
$$
         \epsilon^{mq-\alpha}\delta^{nq-\alpha}
                           F(\epsilon T,v+\delta Q).
$$
逐项选 $R$ 充分大作对角，(2) 给所述连续极限。给另一端取固定位置的真二荷，(2) 首式同样成立。故以镜面取另一侧时，(1) 的范数、与 $Y$ 的配对均有相应极限，相减即证 (1)。原格上也有同样的强替换，在距原点 $R/2$ 的镜面下，
$$
     \left\|\frac{\kappa_r}{b_R g_r^m}
            \prod_{i\in T} z_{[r t_i]}^{\sigma_i}
                           -L(T)\frac{z_0^2}{b_R}
      \right\|_{\rm ref}\longrightarrow0 ,
$$
其中 $\sigma_i=\pm1$。这里的 $\mathcal D$ 限制只针对两点中介，不限制净二荷词中的正负腿方位。
