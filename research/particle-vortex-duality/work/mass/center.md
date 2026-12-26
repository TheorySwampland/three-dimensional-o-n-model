# 一枚正窗替代实频带上的矩阵比较

**条件推导，待复核。** 沿用[热导数与加倍虚频](response.md)的三维自由 XY。以下给出一组只比较两个概率分布的充分条件。一项测试中心，另一项测试远尾。两项均未对 XY 建立。

## 归一化的能量插入与两枚独立磁端

对固定 $0<\beta<\beta_\chi$，记 $G=G_\beta$、$\chi=\sum_xG(x)$、$m=m(\beta)$、$\xi=1/m$。在几乎处处的逆温上置
$$
 p(x)=\frac{G(x)}\chi,\qquad
 q(x)=\frac{\partial_\beta G(x)}{\chi'},\qquad v=p*p .
$$
$q$ 是[逐键能量协方差](spread.md#只用一项输入)之和的归一化，$v$ 是两枚独立 $p$ 位移之差的分布。记 $\langle p,f\rangle=\sum_xp(x)f(x)$，$\widehat p$ 为其 Fourier 变换。

取 $f:\mathbb R^3\to[0,1]$ 光滑、径向不增、Schwartz，$f(0)=1$，$\widehat f\ge0$ 且紧支，$1-f(y)\asymp\min(1,|y|^2)$。这样一枚窗可如下构造。在 $\mathbb R^5$ 取非负、非零、径向光滑紧支函数 $\psi$，令 $g=|\widehat\psi|^2$。把最后两维积分掉，归一后得 $f$。所得径向式正比于 $\int_{|y|}^\infty r g(r)\,dr$，因为 $g(0)>0$ 故在零点有要求的二次下降。频域为 $\psi$ 自卷积在三维截面上的正倍数。写 $f_R(x)=f(x/R)$。

以下两条足够。

* **中心。** 对所有大二进半径 $R$，仅在 $\xi\ge R$ 时要求
  $$
             \boxed{\quad \langle q,f_R\rangle
                                 \le\langle v,f_R\rangle .\quad}     \tag{C}
  $$
* **远尾。** 对充分大的 $\xi$，取[加倍频率](response.md#一枚频率把磁化率加倍) $s_\beta$ 使 $\langle p,\cosh(s_\beta x_t)\rangle=2$。要求
  $$
            \boxed{\quad \langle q,\cosh(s_\beta x_t)\rangle
                       \le C\langle v,\cosh(s_\beta x_t)\rangle .\quad} \tag{T}
  $$
  右侧基准期望为四。

每个条件只要求在所述温度区间几乎处处成立。则
$$
       \boxed{\qquad \chi(b(R))\asymp X_R\quad(R\to\infty),\qquad
               b(R)=m^{-1}(1/R),\quad X_R=\sum_{Q_R}G_{\beta_\chi}.
              \qquad}                                              \tag{1}
$$
并且 $\xi_2\asymp\xi$。在[共同临界磁列](spread.md#一条共同格距列上的结论)上的任一热磁极限满足 $u\le M_u\le\sqrt2\,u$，其中原格调温为 $b(R/u)$。若 (T) 改用所有充分大的固定倍数 $\Lambda$ 而分别允许各自常数，另保留加倍点，则 $M_u=u$。若 (T) 的比较对所有 $0<s<m$ 一致成立，则[临界点右导数检验](pole.md#每个参数处的可见质量)也适用，几乎每个参数的可见层谱有底部原子。

较强的纯实空间版本为
$$
          q\{|x|_2>r\}\ge v\{|x|_2>r\},\qquad
          q\{|x_t|>r\}\le C v\{|x_t|>r\}\qquad(r\ge0).              \tag{2}
$$
第一式积分 $-df_R$ 给 (C)，第二式按正层求和给全部 $s$ 的 (T)。两条分别用欧氏半径和一个坐标。第二条也可由最大范数尾的同向比较得到，因为 $v\{|x|_\infty>r\}\le3v\{|x_t|>r\}$。另一方面，若三维的[归一热导数矩阵](response.md#实频的矩阵条件)在 $|\theta|\lesssim m_0$ 成立，$m_0$ 为固定小数，则 $\widehat q\le\widehat p^2$ 在该频带成立。乘以 $\widehat f_R\ge0$ 积分就有 (C)，后者只用每个尺度一个积分。

## 由同温二点得到的严格差

记 $M=\langle p,f_R\rangle$、$V=\langle v,f_R\rangle$。以下无条件，
$$
     M\asymp\frac{\sum_{Q_R}G}{\chi},\qquad
     \boxed{\quad M-V\gtrsim M(1-M),\qquad V\lesssim M^{3/2}.\quad}      \tag{3}
$$
第一个比较由正窗的小盒下界、快速尾部和固定倍率盒和比较。说明后两项。对偶环面按归一 Haar 积分，格点采样的 Fourier 权为 $\omega_R(\theta)=R^3\widehat f(R\theta)$，大 $R$ 时无周期副本重叠，总质量为一。因此
$$
                  M=\int\omega_R\widehat p,\qquad
                  V=\int\omega_R\widehat p^2.
$$
由[同温低频比较和滑动红外](../../../ising-to-o-n/work/infrared/scale.md#fejér-核与滑动红外界)，在权的固定倍 $1/R$ 支撑内
$$
      c M\le\widehat p(\theta)\le
                 \min\left(1,\frac{C M}{R^2|\theta|^2}\right).
$$
$\widehat p$ 取零频值一。于是积分 $\widehat p(1-\widehat p)$ 得 (3) 第一条框内估计。另一条用 $s=R|\theta|$ 在固定有界段上积分 $C s^2\min(1,C M^2/s^4)$，分界取 $\sqrt M$。这里三维的幂 $3/2$ 严格大于一。

还需对 $\xi\ge R$ 成立的
$$
                  1-M\gtrsim m^2\xi_2^2.                             \tag{4}
$$
因 $1-f_R(x)\gtrsim1-\cos(mx_t)$，用[层谱混合](response.md#一枚频率把磁化率加倍)的实频式即可。这条下界只用当前温度。

## 先使中心质量离开一

固定大二进 $R$，从 $\beta=b(R)$ 至 $\beta_\chi$，以 $\log\chi$ 为变量。因最近邻键自身方差严格正，在每个亚临界紧区间变元无妨。由 (C)、(3)，
$$
       \frac{dM}{d\log\chi}=\langle q,f_R\rangle-M
             \le-c M(1-M),\qquad
       \frac{d(\chi M)}{d\chi}=\langle q,f_R\rangle
             \le C M^{3/2}.                                         \tag{5}
$$
另一方面，由[加倍点的移动 (9)](response.md#频率移动与热差)、(T) 和 (4)，
$$
   |d\log s_\beta|
         \le C m^2\xi_2^2\,d\log\chi
         \le C'(1-M)\,d\log\chi
         \le -C''d\log M .
$$
在 $b(R)$ 到 $b(A R)$ 积分，由 $m/\sqrt2\le s_\beta<m$ 得
$$
                         M(b(A R))\le C A^{-c'}
$$
对一切 $A\ge2$，常数不依赖 $R,A$。故取一个固定大 $A$，使中心质量足够小。

## 再让中心总量收敛

写 $Y=\chi M$，从 $b(A R)$ 起由 (5) 积分 $dY/d\chi\le C(Y/\chi)^{3/2}$。以 $Y_0,\chi_0,M_0$ 记此起点的值，则
$$
                 Y^{-1/2}\ge Y_0^{-1/2}-C\chi_0^{-1/2}
                         =Y_0^{-1/2}(1-C\sqrt{M_0}).
$$
按上节选 $A$ 使括号至少为一半。送 $\beta\uparrow\beta_\chi$，正权与增边给
$$
                    X_R\lesssim Y(b(A R))\le\chi(b(A R)).
$$
另一侧由[指数尾](limit.md#同一格距和磁单位)，对任意实 $T$ 取 $A R\le T<2A R$ 并用临界盒和固定倍率比较即得 (1)。

由 (1)，$\chi(b(2T))/\chi(b(T))$ 一致有界，故 (T) 及[只控制虚频的估计](response.md#只控制虚频的部分结果)给 $\xi_2\asymp\xi$。谱底结论由[有限倍数 (13)](response.md#固定的有限倍数控制可见谱底)，全部 $s$ 的比较则由[边界热响应 (1)](pole.md#无条件的边界公式)接续。

## 两项中哪一步尚缺

(C) 要求热导数归一后在中心不超过独立两端。式 (5) 实际只需 $\langle q,f_R\rangle\le M-cM(1-M)$ 和 $\langle q,f_R\rangle\lesssim M^{1+\epsilon}$，任意固定 $\epsilon>0$ 都可。仅有逐点 $\partial_\beta G\le C G*G$ 在归一后要付 $\chi^2/\chi'$，既缺少第一条中的严格差，也没有给第二条的统一常数。反过来，只给 $\langle q,f_R\rangle\le C V$ 并允许未知的 $C>1$ 可用于第二步，在 $M$ 靠近一时仍不能支付第一步。
