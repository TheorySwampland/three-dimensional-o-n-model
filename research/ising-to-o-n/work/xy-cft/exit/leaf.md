# 有界似然和扣除响应后的两端加法

**条件推导，待复核。** 沿用[环上乘积](ring.md)的真实报告和[基场响应密度](../isolation/density.md)。以下对似然本身作分解，允许在三块中先删去不关心的坐标。下标总表示取相应边缘。以 $Y$ 表一张高精度报告，$p,q$ 为两种报告密度，置
$$
  \mu=(p+q)/2,\quad \ell=(q-p)/(p+q),\quad
      r=\ell-\frac{p}{p+q}v,\qquad d=H(p,q).
$$
$v$ 是在 $p$ 上的有号响应密度，子表 $J$ 上 $v_J=E_p[v\mid Y_J]$。允许 $v=0$。对每个子表及另加独立噪声的表，
$$
     r_J=\frac{q_J-p_J-p_J v_J}{p_J+q_J}
                              =E_\mu[r\mid Y_J].                   \tag{1}
$$
该式是关于同一信号律下的**混合**后验。下文的屏蔽始终只检验两种单场。

## 分离的两份条件差

把报告分为 $L,B,R$。$B_-,B_+\subset B$ 是两份不交子环，以下分布的总变差均用事件差的上确界。对 $S=p,q$ 要求
$$
 \begin{split}
         \operatorname{TV}( S,\ S_{BR} S_{L\mid B_-})&\le e,\\
         \operatorname{TV}( S,\ S_{LB} S_{R\mid B_+})&\le e .
                                                               \tag{2}
 \end{split}
$$
另设 $LB_-$ 和 $RB_+$ 的窗支撑以至少 $M\ge2$ 的径向比例分开，独立辅助噪声分别在两侧。要求两场有[有限谱准备](rare.md#一致径向准备)，给定以下 $N<\infty$ 后只用一片足够大的有限谱带。则
$$
       \boxed{\qquad
         \|\ell-\ell_{LB}-\ell_{BR}+\ell_B\|_{L^2(\mu)}
              \le C_N(d^{1.8}+M^{-N}d+\sqrt e).
            \qquad}                                                \tag{3}
$$
$n$、$M$ 与 $d$ 的大小关系任意。

置 $\widetilde S=S_B S_{L\mid B_-} S_{R\mid B_+}$。由 (2) 和投影收缩，$H(\widetilde S,S)\le2\sqrt e$。对全表或任一子表，沿用[两密度向量归一](ring.md#额外的似然只在远端)，有 $\|\ell_J-\widetilde\ell_J\|_{L^2(\mu)}\le C\sqrt e$。令
$$
       s=\ell_B,\qquad
       u=\frac{q_{L\mid B_-}-p_{L\mid B_-}}
                      {q_{L\mid B_-}+p_{L\mid B_-}},\quad
       z=\frac{q_{R\mid B_+}-p_{R\mid B_+}}
                      {q_{R\mid B_+}+p_{R\mid B_+}}.
$$
则 $\|u\|_{2,\mu}+\|z\|_{2,\mu}\le C d$，由[条件比 (4)](ring.md#额外的似然只在远端)。写 $x\oplus y=(x+y)/(1+xy)$，则四份带波浪号的有界差依次为 $s\oplus u\oplus z,\ s\oplus u,\ s\oplus z,\ s$。

它们的交错和至多 $C|u z|$。当 $|u|,|z|\le1/2$，在这两个参数上取一次混合偏导，因各次分母在该范围内至少为 $1/2$，导数一致有界。否则如 $|u|>1/2$，直接按 $|x\oplus z-x|\le2|z|$ 分两项即可。无需控制靠近单侧奇异时的裸似然。

在 $p,q$ 各自的真律上，对 $u^2,z^2$ 用[低带投影 (1)](rare.md#一致径向准备)。二阶范数均为 $O(d)$，$1+\delta$ 阶范数为 $O(d^{2/(1+\delta)})$。取 $b>2N$，以 $d^{1/(100b)}$ 为投影参数，取足够大的 $b'$，两者的 $[0,b]$ 投影范数均为 $O(d^{1.8})$。真空可直接按 $O(d^2)$ 处理。故
$$
                    E_\mu[u^2 z^2]\le C_N(d^{3.6}+M^{-2N}d^2).
$$
合得 (3)。零距离时直接成立。这里保留了高能项上原来的 $d^2$，所以 $M$ 也可以仅为 $\log(1/d)$ 的固定正幂。也可用[原格稀有事件 (4)](annulus.md#固定环的正对数尾)作替代，不过该版余量没有这个 $d^2$。

## 保留余差自身的因子

设 $\|v\|_{L^{2+\delta}(p)}\le d_0$，$0<\delta\le1$，且
$$
      \|v-v_{LB}-v_{BR}+v_B\|_{L^2(p)}\le a .
$$
后一项可用[真端加法 (2)](../isolation/additive.md)，这时多要求两道环的一端能读真记录。令 $d_*=\|r\|_{L^2(\mu)}$，$d+d_0\le D_0\le1$。则有 $\tau>0$ 只依赖 $\delta$，使
$$
    \boxed{\quad
      \|r-r_{LB}-r_{BR}+r_B\|_{L^2(\mu)}
            \le C_N\left(M^{-N}d_*+D_0^{1+\tau}+a+\sqrt e\right).
          \quad}                                                    \tag{4}
$$
特别地，减去密度后不在 $M^{-N}$ 项中支付已减掉的一阶量。

首先取 $T=D_0^{1/2}$，将四份 $v_J$ 分别裁到 $[-T,T]$，记为 $w_J$。由于 $c_J=p_J/(p_J+q_J)=(1-\ell_J)/2$，有
$$
 \|c_J(v_J-w_J)\|_{2,\mu}
       \le C\|v_J-w_J\|_{2,p}
       \le C D_0^{1+\delta/4},\qquad
 \|(c_J-\tfrac12)w_J\|_{2,\mu}\le C T d.
$$
故可将每份 $c_J v_J$ 换为 $w_J/2$。四份 $w_J$ 的交错和在 $p$ 下有界于 $a+C D_0^{1+\delta/4}$，用上确界 $4T$ 及全表距 $d$ 换到 $\mu$ 只多付 $C T d$。

其次，$\|w_J\|_{2,\mu}\le C D_0$ 也由有界检测换测度得到。而 $\ell_J-w_J/2$ 的模至多二，二阶范数至多 $d_*+C D_0^{1+\delta/4}$，这里用了 (1)。故对任意子表
$$
                  \|\ell_J^2\|_{2,\mu}\le C(d_*+D_0^{1+\delta/4}).
$$
因为 $u=(\ell_{LB_-}-\ell_{B_-})/(1-\ell_{LB_-}\ell_{B_-})$，所以
$|u|\le2(|\ell_{LB_-}|+|\ell_{B_-}|)$，$z$ 同理。投影步骤的高带于是改付 $C M^{-2N}(d_*+D_0^{1+\delta/4})^2$，低带不变。合得 (4)，可取 $\tau=\delta/4$。全程没有对 $v$ 在 $q$ 真律或混合律下假设二阶矩。

### 两份真实似然

对[整表配对](factor.md#两个真实概率)中的 $A_p=2\ell+\ell^2$、$A_q=\ell^2$，可在 $p$ 侧用 $A_p-v$。式 (3)、(4) 同样适用于 $A_p-v$ 在 $p$ 下的交错和及 $A_q$ 在 $q$ 下的交错和。实际只需把 $s\oplus u\oplus z$ 等四项分别代入固定多项式，交错和仍由 $C|uz|$ 上盖。各子表上的单独二阶范数也都至多 $C(d_*+D_0^{1+\tau})$，由上述 $w_J$ 比较及 $\ell_J^2$ 的界即得。
