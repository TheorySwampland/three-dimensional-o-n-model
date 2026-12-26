# 两种高荷主幂的三半增长及相对差判据

**条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁场极限 W](../normalization.md)及[标准柱曲率 H](../../os/vector/twist.md)。用[硬端角谐波的一致指数](../smoothing/ladder.md) $\lambda_j$ 和[同号磁团的主幂](exponent.md) $p_j$，$\lambda_0=p_0=0$。以下常数与 $j$ 无关。则对所有正整数 $j$，
$$
 \boxed{\begin{gathered}
              c j^{3/2}\le\lambda_j\le p_j\le C j^{3/2},\\
               c\sqrt j\le p_j-p_{j-1}\le C\sqrt j .
       \end{gathered}}                                              \tag{1}
$$
这里不预设共形。用[固定剂量正场检验 U](../winding/replace.md)，有
$$
         \boxed{\qquad
           {\rm U}\quad\Longleftrightarrow\quad
                 \limsup_{j\to\infty}\frac{\lambda_j}{p_j}=1.
                 \qquad}                                           \tag{2}
$$
若 U 失效，则 $p_j-\lambda_j\ge c' j^{3/2}$ 对所有充分大的 $j$ 成立。仍未证明这一差额小于三半主项。

## 硬端的下界

用[薄壳传输 (5)–(6)](../../../../particle-vortex-duality/work/shell/charge.md#三维的一枚薄壳)。令 $m=\lceil\sqrt j\rceil$，每个半径 $32m\,2^i$ 到其二倍的环带，对共同转角的第 $j$ 荷有一致的 $\exp(-c j^{3/2})$ 上界。两壁形状固定全正也可以直接用。故在内外半径 $s,R$ 间用[嵌套传输](../wire.md#两张角表的共同转角)，只有 $O(1+\log j)$ 个二进倍率可能因 $s$ 太小或端部取整而未用。把这部分计入依赖 $j$ 的前因子，即得 $\lambda_j\ge c j^{3/2}$。$\lambda_j\le p_j$ 见[两种磁窗与接线](../comparison/lag.md#结论)。

## 互离的磁腿

令 $Q_t$ 为最大模格盒，$a_t^2=G_\infty(0,t e_1)$ 为全格零场轴值。记 $U_t$ 为 $Q_t$ 均匀概率窗。给定整数 $N\ge4$，$h=2^N t$，取 $V_h$ 为 $2h e_1+Q_{\lfloor h/8\rfloor}$ 的均匀窗。写 $C$ 为复荷矩，每个窗标签独立取位。由[单端主幂 (1)](lower.md#一枚中介窗给全部同号团的统一下界)及[远端模板 (2)](../winding/template.md#不用正场检验的任意同号内团与远磁模板比较)，
$$
         \lim_{t\to\infty}
            \frac{C_\infty(jU_t-jV_h)}{(a_t a_h)^j}
                             \asymp_j 2^{-Np_j}                     \tag{3}
$$
于充分大的 $N$。模板只在这一步使用，费用可以依赖 $j$。以下在这个固定宽度窗口内取下界，使每层的费用一致。

在 $[-1/32,1/32]^2$ 中取 $j$ 个两两相隔至少 $1/(40m)$ 的向量 $v_i$，可用 $m\times m$ 方格。设 $x$ 为第一坐标，$y$ 为后两个坐标。在原格中取互离的 $j$ 个自由子图
$$
     \mathcal C_i=\{(x,y):t/4\le x\le3h,\quad
                               |y-x v_i|_\infty\le x/(200m)\}.
$$
取小的固定 $\epsilon>0$。沿每根中心线从 $b=t/2$ 到 $b=2h$，在 $(b,bv_i)$ 附近最近格点处取半径 $l_b=\lfloor\epsilon b/m\rfloor$ 的格盒 $F_b$。每次 $b$ 乘 $1+\epsilon/m$，最后一步直接停在目标上，至多 $C m(N+1)$ 段。$F_{t/2}$、$F_{2h}$ 分别在 $U_t,V_h$ 的支撑内。

在一座或相邻两座这样的格盒上，对于任意两点 $a,a'$，
$$
   G_{\mathcal C_i}(a,a')\ge c a_{l_b}^2,\qquad
        \sup_{a\in F_b}\operatorname{Av}_{a'\in F_b}
                           G_{\mathcal C_i}(a,a')\le C a_{l_b}^2.     \tag{4}
$$
确实两点距离至多 $6l_b$，周围半径 $L l_b$ 的邻域完整，其中 $L$ 可先固定足够大再取 $\epsilon$ 小。这一步在 $j,N$ 固定、$t$ 足够大时使用。按[完整邻域的逐点比较](../arm/transfer.md#真实外端)，从全格剪掉出域的路至多损失 $C a_{\lfloor c L l_b\rfloor}^2$，全格点积在此距离至少为 $c' a_{l_b}^2$，由正规变化即得下界。上界是全格二点行和。相邻的单位有固定比值界。

在每份子图中用[中介窗中位数 (3)](../hitting/median.md#结论)，只取一枚正腿，按所有相继的 $F_b$ 逐次串联。以 $M(F,F')$ 表两点在两盒独立均匀时复点积的中位数，由 (4) 得相邻时 $M(F_b,F_{b'})\ge c a_{l_b}a_{l_{b'}}$，中介费至多为 $C a_{l_b}^2$。于是
$$
       M(F_{t/2},F_{2h})
            \ge e^{-C m(N+1)} a_{l_{t/2}}a_{l_{2h}}
            \ge e^{-C' m(N+1)} a_t a_h .                           \tag{5}
$$
两点均匀平均至少为中位数的一半。这里不以整团使用中位数比较，故每段常数与 $j$ 无关。

在 (3) 的原格矩中，只取第 $i$ 对标签各落在上述第 $i$ 根的两端格盒，所占比例至少 $c_j>0$，不依赖 $N$。由 Ginibre 删至上述互离子图的并，在该图上矩为各点积的乘积。故 (3) 的左侧至少为
$$
                       c_j e^{-C j m(N+1)} .
$$
取 $N\to\infty$，得到 $p_j\le C j^{3/2}$。由 $p_j$ 凸及 $p_0=0$，
$$
            p_j/j\le p_j-p_{j-1}\le(p_{2j}-p_j)/j ,
$$
证得 (1)。

## 增量和相对误差

若 U 成立，[两次硬端替换](../comparison/lag.md#两种磁窗与原格接线)使 $\lambda_j=p_j$ 对所有 $j$ 成立。若 U 失效，给定 $1\le b\le j/2$，由[多弱根的增量 (1)](cone.md#多枚弱根的硬荷增量至多为三半幂)及 (1)，
$$
          p_j-\lambda_j
              \ge p_j-p_{j-b}-C b^{3/2}
              \ge c_1 b\sqrt j-C b^{3/2}.
$$
先固定 $0<\eta<1/2$ 使 $C\sqrt\eta\le c_1/2$，再取 $b=\lfloor\eta j\rfloor$，得到所称的差额下界。用 (1) 的上界即得 (2)。此处用的是每一整数荷的原始 $\lambda_j$，无需对它作凸包。

## 实参数的平均

对 $\theta\ge0$ 取
$$
      L(\theta)=\sup_{j\ge0} (j\theta-\lambda_j),\qquad
      P(\theta)=\sup_{j\ge0} (j\theta-p_j).
$$
则 $P(\theta)\asymp L(\theta)\asymp\theta^3$ 对充分大的 $\theta$ 成立，由 (1) 取连续极值及其最近整数即可。由[增量后的共轭差](cone.md#斜率的后果)，U 失效时 $L(\theta)-P(\theta)\ge c\theta^3$ 对全部充分大的 $\theta$。于是还有
$$
     {\rm U}\quad\Longleftrightarrow\quad
       \limsup_{\theta\to\infty} P(\theta)/L(\theta)=1
        \quad\Longleftrightarrow\quad
       \liminf_{T\to\infty} T^{-4}
          \int_0^T [L(\theta)-P(\theta)]\,d\theta=0 .
$$
这里实参数只作用在已取好的指数上。如何把大实参数的两项化成同一种原格有限图读数仍是缺口。
