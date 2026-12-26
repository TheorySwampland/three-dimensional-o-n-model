# 在任意余图上按坏点体积估计实际时间

**原格推导，待复核。** 取[单端交换](exchange.md)、[两端交换](pair.md)的余图 $p$。记 $m=M(h)$、$\lambda=hm$、$\chi=m/h$、$T_*=U/\lambda$、$q=\lambda s^3\le1$。$K_p,H_p,G_p$ 包含各腿的当前振幅。在任意给定 $p$ 上定义
$$
 \begin{aligned}
      Z_0&=\lambda\#\{y:m_y^p<m_V/4\},\\
      W_0&=\lambda\sum_{\substack{t=2^j\le s\\j\ge0}}
              (s/t)^{1/2}\#\{y:G_p(y,f_{y,t})<c_2 g_t\}.
 \end{aligned}
$$
下文对两普通端 $u,b$ 分别记 $K=K_p(u,b)$、$H=H_p(u,b)$。以[两端余项 (1)](pair.md#需要保留的量)写
$$
        \mathcal R=K+R_{\rm dir}
               +\sum_{t=2^j\le s,\ j\ge0}
                    (t/s)^4[R_{\rm field}(t)+R_{\rm near}(t)] .
$$
权 $(t/s)^4$ 用来吸收一个近终点对的费用，不要求对所有半径取上确界。

## 结论

任意给定 $\epsilon>0$，可取充分大固定奇数 $M$，有
$$
 \boxed{\quad
   \int (D/T_*)\,d\mu^p_{u b}
       \lesssim_\epsilon (1+W_0)^\epsilon
          \left[K+H+(1+Z_0)^2 K^{1-1/M}\mathcal R^{1/M}\right].
 \quad}                                                            \tag{1}
$$
对 $K=0$ 左边为零。常数不需要 $m_u^p,m_b^p$ 的正下界。证明分两步。高磁点上的单端稀疏时间比[核的极大值](../antibubble/maximum.md)所需的幂多一个正隙。低磁点则在两端交换的高阶估计后只留下 $\mathcal R$ 的小幂。

## 选取集中的盒

先给出两种估计共用的确定性选择。用 $\theta$ 表 $\lambda$ 倍的点数，$E$ 为待计点集。对某条实际路，把它在 $E$ 的时间记为 $T_E$。设 $T_E>0$。固定很小的 $\gamma>0$，在所有二进 $r\le s$ 的坐标分盒及各盒的固定倍放大上最大化
$$
                (s/r)^\gamma T_{E\cap Q}.
$$
每档用有界重叠、边长与 $r$ 同阶的盒族，使每个半径 $r$ 的球可用有界个这样的盒覆盖。全体格点再作一个候选，权为一，所选时令 $r=s$。记所选盒为 $Q$，$v=r/s$。因任一较小球也由有界个相应档的盒覆盖，对 $1\le R\le r$ 有
$$
       T_{E\cap Q}\ge v^\gamma T_E,\qquad
       \sup_w T_{E\cap Q\cap Q_R(w)}
                   \lesssim (R/r)^\gamma T_{E\cap Q}.
                                                                    \tag{2}
$$

在 $E\cap Q$ 中从最大的不超过 $c_3r$ 的二幂起，每次半径减半，按首次满足 $G_p(y,f_{y,t})\ge c_2g_t$ 的半径 $t$ 分点。到 $t=1$ 收下全部剩余点。记档号为 $n\ge0$，在所用的大 $r$ 上 $t\asymp c_3r\,2^{-n}$。取很小的 $\eta>0$。有一档 $E_{Q,n}$ 承担至少 $c_\eta 2^{-\eta n}T_{E\cap Q}$ 的时间。取
$$
                 l=\lfloor c_4 r\, 2^{-2\eta n/\gamma}\rfloor .
$$
先取 $\eta<\gamma/4$，再取小 $c_4$，最后取更小的 $c_3$。当 $r$ 超过一个固定常数时，$l$ 至少为一且 $t/l$ 满足两种交换的要求。由 (2)，按所选档的时间独立抽取 $M$ 点，出现一对距离小于 $l$ 的概率至多为 $C M^2 c_4^\gamma 2^{-\eta n}/c_\eta<1/2$。故
$$
        (T_E/T_*)^M\lesssim_{M,\eta}
          v^{-M\gamma}2^{M\eta n}
            \sum_{y_1,\ldots,y_M\in E_{Q,n}}^*
                           \prod_i(T_{y_i}/T_*).                   \tag{3}
$$
先对所有同档候选盒的右侧求和，再取期望及 $M$ 次根，最后对 $r,n$ 求和。若选到有界 $r$，直接用 $T_E/T_*\lesssim s^\gamma/T_*$，因每点时间不超过一。

写 $L=\theta(E)$，$L_{Q,n}=\theta(E_{Q,n})$。在固定 $r,n$ 上，$\sum_Q L_{Q,n}\lesssim L$，且
$$
       L_{Q,n}\lesssim \min\{L,\ v^3,\ (1+W_0)2^{-n/2}\}
                                                                    \tag{4}
$$
对普通盒成立。第二项用 $\lambda r^3\le v^3$，第三项在 $n\ge1$ 时用前一档的失败。全图候选只有一个，(4) 中 $v^3$ 换成 $\max(1,L)$，最后一项上界可再乘 $1+L$ 以计 $n=0$。

## 高磁点上的一个弱端

固定
$$
        2\Delta/3<\alpha<1-D_2/3 .
$$
这是非空区间，因 $2\Delta<D_2<3/2$。若 $L\le1$ 且 $m_y^p\ge m_V/4$ 对 $E$ 的各点均成立，则
$$
       \boxed{\quad
        A=\mathbb E_u^p(T_E/T_*)
                \lesssim_\epsilon L^\alpha(1+W_0)^\epsilon .
       \quad}                                                       \tag{5}
$$
这里 $m_u^p>0$，$\mathbb E_u^p$ 用 $\mu^p_{uh}/m_u^p$。在[单端交换 (1)](exchange.md#结论)中可以删掉 $J$。事实上当一枚弱臂走到双荷、其另一腿接本中心的辅助端 $w$ 时，对真实双桥使用[以 $h$ 作中间腿](../amplitude/face.md#通过一个中间端换位)，
$$
   B_y^p(u,w)
       \le 2\frac{K_p(y,u)}{m_y^p}B_y^p(w,h)
            +2\frac{K_p(y,w)}{m_y^p}B_y^p(u,h)
       \lesssim b_t K_p(y,u)+(g_t/m)B_y^p(u,h).
$$
对 $y$ 求和后用 Ward 和 $2\sum_{y\in E}B_y^p(u,h)=m_u^p T_* A$。原 $m_u^p b_t J/h$ 就可改为 $C m_u^p b_t(1+A)/h$，因为 $U/g_s\lesssim b_t/g_t$。$t=1$ 的无辅助版本本来不含 $J$。

在 (3) 使用这一版，并对盒求和。每档的贡献至多为
$$
     C_M v^{-\gamma} 2^{\eta n}
           (s/t)^{16/M}(s/l)^\rho
           (\max_Q L_{Q,n})^{1-3/M}(1+A)^{1/M},                    \tag{6}
$$
固定 $\rho>D_2$ 且 $\rho+3\alpha<3$。确实已留一份 $L_{Q,n}$ 对盒求和，其余低阶时间直接以 $A$ 支付。

说明求和的余量。将 $1-3/M$ 中的 $\alpha$ 给 (4) 第一项，$\beta>\rho/3$ 给第二项，另给第三项一个任意小的固定正幂 $\omega<\epsilon/2$。可使三者之和严格小于一。先取 $\gamma<3\beta-\rho$ 充分小，随后选 $\eta$ 使
$\eta(1+2\rho/\gamma)<\omega/4$，再把 $M$ 取足够大。于是 (6) 可按 $v$ 和 $2^{-n}$ 两个几何级数求和。选到有界 $r$ 时，$L\ge\lambda$，由 $U\gtrsim s^{-\rho}$、$\lambda\le s^{-3}$ 得 $s^\gamma/T_*\lesssim L^\alpha$。最后吸收 $(1+A)^{1/M}$，必要时一开始将 $\omega$ 再减小，得到 (5)。

## 从一个弱端到两个

对高磁点，有
$$
     B_y^p(u,b)\lesssim
         m^{-1}[K_p(y,b) B_y^p(u,h)+ K_p(y,u) B_y^p(b,h)]           \tag{7}
$$
同样以 $h$ 为中间腿。取 $m_b^p>0$。记 $P_y=K_p(b,y)/(m_b^p m)$，则 $\lambda\sum_y P_y=1$。对高磁点集 $F$、$\lambda |F|\le1$，有
$$
          \lambda\sum_{y\in F}P_y
                  \lesssim (\lambda |F|)^{1-\sigma},
               \qquad 2\Delta/3<\sigma<\alpha .                     \tag{8}
$$
由[横向核极大值 (1)](../antibubble/maximum.md#比值不等式)取 $F$ 均匀概率 $f$。行均值的上界为 $C m^2(\lambda |F|)^{-\sigma}$，因 $K_p\le G_p\le G$，可用[截断距离比较](exchange.md#固定数目标签的上界)。具体地，当 $|F|\le s^3$ 时以半径 $|F|^{1/3}$ 切开，均值上界为 $C m^2(s^3/|F|)^\sigma$；当 $|F|>s^3$ 时在半径 $s$ 处切开，付 $C m^2$。再用 $q\le1$。$F$ 上 $m_y^p\ge m_V/4$，代入极大值估计即得 (8)。

按 $P_y$ 递减排列高磁点，分为每组 $\lfloor1/\lambda\rfloor$ 点的块，最后一组可不足。第一块按序号再分二进档。起始序号为 $j$ 的档，最大 $P_y\lesssim(\lambda j)^{-\sigma}$，而该档在 $\mathbb E_u^p$ 下的归一时间由 (5) 至多 $C(\lambda j)^\alpha(1+W_0)^\epsilon$。因 $\alpha>\sigma$ 可求和。其余各块的 $P_y$ 最大值之和受前一块的均值之和控制，至多为常数，每块仍用 (5)。故 (7) 给出的合计，除以 $T_*$ 后至多为
$$
            C_\epsilon(1+W_0)^\epsilon m_b^p m_u^p
                    \le C_\epsilon(1+W_0)^\epsilon(K+H).
$$
末步用非负纵向协方差。若某端磁化为零，相应各条路质量为零。

## 低磁点

取 $E$ 为全部低磁点，故 $L=Z_0$。将 (3) 用于 $\mu^p_{u b}$ 的时间并套[两端交换 (2)](pair.md#需要保留的量)。对同档盒求和时，$L_{Q,n}^{M-4}$ 留一份用总和估计，$L_{Q,n}^{M+1}$ 的额外各份以 $1+Z_0$ 计。又有 $R_p(t)\le(s/t)^4\mathcal R$。故每档对未归一一阶时间的贡献至多为
$$
 C_M K^{1-1/M}\mathcal R^{1/M}
     v^{-\gamma}2^{\eta n}(s/t)^{36/M}(s/l)^\rho
                 (1+Z_0)^{6/M}(\max_Q L_{Q,n})^{1-5/M}.
$$
用 (4) 第二、三项按 (6) 的次序求和，全图候选多出的 $1+Z_0$ 只须付一次。合计至多为 (1) 右边的第二项。小 $r$ 情形只付 $C K$ 即可。这就证明 (1)。
