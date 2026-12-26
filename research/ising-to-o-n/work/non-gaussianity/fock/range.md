# 用二荷时间控制远离两真端的小盒

**研究推导，待复核。** 在[双弱端卷积](weak.md)的三维最近邻、零场铁磁单位球面，固定 $N=3,4$，先在偶周期磁化率端点取周期热力学极限。把入射到变差标记的第一条真实桥留到角荷合并以后，能把普通上增长 $x$ 的要求换成二荷时间上增长 $p$。不用 W。

## 结论

用 $\sqrt2$ 倍单轴二点 $G$，$z_i=s_i^1+\mathrm i s_i^2$，取
$$
 \begin{gathered}
    a_l=l^{-3}\sum_{i\in Q_l}G(0,i),\quad
    b_l^2=\langle z_0^2\bar z_{l e_1}^2\rangle,\quad
    B_l=\max_{1\le j\le l}(j/l)^3 b_j,\qquad
                 \theta_l=B_l/a_l,\\
    p=\limsup_{l\to\infty}\log_l(l^3 b_l),\qquad
                   \lambda=3-p,\qquad \kappa=3-8\lambda/5 .
 \end{gathered}
$$
格点端 $w,u$，$d=1\vee|w-u|_\infty$。非负窗 $f$ 支于 $o+Q_D$，$f_i\lesssim D^{-3}/\sqrt{a_D}$。两端离盒较近者的中心距记为
$$
                 r=\min\{|w-o|_\infty,|u-o|_\infty\}\ge4D .
$$
各距离限在 $R$ 的任意预定多项式内。在未归一普通桥 $\mu_{wu}$ 上读当前磁二点 $V_t$。若 $9/8\le p<18/11$，固定 $L>0$，对 $0<\eta\le1$ 有
$$
 \boxed{\begin{aligned}
 &\limsup_{\rm vol}\mu_{wu}
       \left\{\sup_t|V_t(f,f)-V_0(f,f)|\ge\eta\right\}\\
 &\qquad\lesssim_*\eta^{-2} a_d
      \begin{cases}
       r^\kappa(a_r/a_D)^{3/5}, &p\le3/2,\\
       r^{\,3-11\lambda/5}a_D^{-3/5}, &3/2<p<18/11
      \end{cases}
                         +O(R^{-L}) .
 \end{aligned}}                                                      \tag{1}
$$
星号允许任给小幂 $R^\epsilon$。第二行的 $p>3/2$ 情形在证明中只用 $\lambda\le3/2$，也可在 $p=3/2$ 取该行。

当 $r\ge R^\delta$，$G(w,u)\asymp a_d$，例如端距为宽二荷纪录，将 (1) 除以 $G(w,u)$ 得概率界，$L$ 可先放大。在 $p<3/2$ 时，只要 $D\le r^\gamma$ 且
$$
                      0\le\gamma<4-\tfrac83 p,
$$
固定 $\eta$ 就有幂次衰减，因为 $a_r/a_D\lesssim D/r$。特别 $p=9/8$ 不再要求 $x=9/8$，任何 $\gamma<1$ 均可用。第二种情形利用 $a_D\gtrsim D^{-2}$ 可取 $0\le\gamma<(11\lambda-15)/6$，在 $p=3/2$ 给出 $1/4$ 以下的幂。不同 $f$ 的交叉二点可对相同盒内的非负两窗及其和作极化。

## 保留第一根真腿

固定 $R$，先在有限图用[换端和分部积分](reserve.md#连续有限变差与预测)，把停时加上出 $Q_{R^J}(o)$ 的截止，记此大盒为 $E$。按[双弱端 (2) 的推导](weak.md#有限图)，(1) 左边乘 $\eta^2$ 至多为固定倍数的
$$
 \eta G(w,f)G(u,f)+
              \int V_*(u,f) B_E\,d\mu_{wf},
$$
另有出盒例外。这里 $B_E$ 表只对活动点在 $E$ 中的时刻计总变差。出盒例外先固定 $J$ 足够大，由[六面估计](../twoplane/cut.md#总代价)达到 $O(R^{-L})$。有限图中的初始二点仍按其热力学极限记写。以下估计变差项，第一项由 $G(w,f)G(u,f)\lesssim a_d a_r/a_D$ 最后直接合并。

改用初始角块平方振幅 $q$，$M_i=\mathbb E[2s_w^3s_i^3\mid q]$。给出 $q$ 后，帽表示含实际半径的圆周图均值，置
$$
      L_i(f)=\widehat{z_i\bar z_f},\quad
      C_m(f)=\widehat{z_i^m\bar z_f^m},\qquad H(f)=C_2(f).
$$
$C_m$ 略去活动点 $i$ 的下标。沿[实际切口 (3)](variation.md#在实际时刻切开)先在当前球面把两根剩余桥和径向导数的上界放到一张角表上，再把已读真前段放入补块。这次将 $M_i$ 留在期望内。于是变差项至多为
$$
             C\sum_{i\in E}
                    \mathbb E[M_i H(f)L_i(f)L_u(f)].                \tag{2}
$$
这里仍可在 $i$ 处撤去升半径。只须将 $q_i$ 限在 $[1/4,1/2]$，由[同时保留可见核](current.md#热项的一份三荷)，$M_i$ 与已经升高的角矩的乘积在这一步至多损固定倍数。最后把角表上的两条指定桥上控为一荷乘积。

## 合并两种取向

以下仅用固定阶。按[逐边逐处 (1)–(2)](../returnpath/pair.md#结论)有
$$
   B_l\lesssim_* l^{-\lambda},\qquad \theta_l\lesssim1,\qquad
       a_l\lesssim (h/l)a_h,\qquad
       h^3a_h\le l^3a_l\quad(h\le l).
$$
在一档 $l$ 内，$l\ge D$ 为 $i$ 到 $o$ 的距离档，用 $l=D$ 包括距离至多 $2D$ 的位置，随后各档取 $l=2D,4D,\ldots$，距离在 $(l,2l]$。记
$$
   z=\min\{l,\,1\vee|i-w|,\,1\vee|i-u|\},\quad
   W_i=a_{1\vee|i-w|},\quad U_i=a_{1\vee|i-u|},\quad
   F_i=a_l/\sqrt{a_D},\quad b=a_{|u-o|}/\sqrt{a_D}.
$$
先看 $l>D$。此时所有窗标签至少距 $i$ 为 $c l$。对 $m=2,3$，
$$
        \mathbb E[M_i C_m(f)L_u(f)]
           \lesssim_* W_i F_i^{m-1}(bF_i+U_i)\theta_z^m .          \tag{3}
$$
确实按[单枚弱腿的两种方向 (4)](weak.md#将弱端保留在两种荷表中)用圆周 Ginibre 合并最后两因子。每一份输出接回真实球面后，$w\to i$ 仍为真指定桥，其余为
$$
           z_i^m z_u\bar z_f^{m+1},
              \qquad z_i^m\bar z_u\bar z_f^{m-1}|z_f|^2 .
$$
在第一份中 $u$ 只接窗，在第二份中可接 $i$ 或窗。窗在两两内配及同固定端配对时依次按实际搭档求和，只用盒和。无论哪种，$i$ 都有 $m+1$ 条外接腿，故可付 $\theta_z^m$。若有标签与 $i$ 重合，将其另作距离一的中心即可。估计不要求其它中心的分离费用。

由[三荷和四次幂](variation.md#同一负源的三荷和四荷)，
$$
               H(f)L_i(f)^5\le 2 C_3(f) G_q(f,f)^2 .
$$
$G_q(f,f)$ 可在任给负幂例外外用任给小幂计，由条件 Jensen 和原窗的真实高矩即可，异常部分按确定多项式上界处理。对 (2) 的被积量用 $4/5,1/5$ 插值，将 (3) 中 $m=2,3$ 的费用合并，故 $l>D$ 时每项至多
$$
               C_* W_i F_i^{6/5}(bF_i+U_i)\theta_z^{11/5}.          \tag{4}
$$

## 活动点进近盒

在 $l=D$ 时，$|i-w|,|i-u|\ge r/2$。按 (2) 中四枚窗标签到 $i$ 的最近截断距离分二进档 $1\le t\le D$。末档延至 $3D$。可将四枚中任一枚限在该档，权记作 $g$，余三枚只限截断距离至少 $t$，仍记作 $f$。置
$$
       \rho=t/D,\qquad Q=a_t/a_D,\qquad e=\rho^3 Q,
       \qquad c/\rho\le Q\le\rho^{-3}.
$$
在此档 (3) 仍适用，将 $\theta_z$ 换作 $\theta_t$。若有一枚窗标签为 $g$，多得因子 $e$。若有两枚，多得 $e^2$。确实，配到 $i$ 的标签可用 $C\rho^3 a_t/\sqrt{a_D}=C e F_i$，配到 $u$ 则只费 $C\rho^3 b$。一枚 $g$ 配一枚 $f$，先对 $f$ 求和，代价为 $O(\rho^3)$。两枚 $g$ 内配至多付 $C\rho^6 Q\lesssim e^2$。此外在任给负幂例外外，
$$
                G_q(g,g)\lesssim_*\rho^6 Q
$$
由同样的条件 Jensen 即得，因为 $g$ 至多为一枚半径 $O(t)$ 的同规范窗乘 $C\rho^3\sqrt Q$。

现证每个 $i$ 在该档的贡献至多
$$
                C_* a_d a_r\,a_D^{3/5}\theta_t^{11/5} e^{4/5}.     \tag{5}
$$
这里 $W_i(bF_i+U_i)\lesssim a_d a_r$。分三种情形。

* 最近的一枚在 $H$ 内。记 $H'=\widehat{z_i^2\bar z_f\bar z_g}$。由 $H'\le H(f)$，可用
  $$
                H'L_i(f)\le (H')^{4/5}
                             \big(H(f)L_i(f)^5\big)^{1/5}.
  $$
  第一份得 $e^{4/5}$。
* 若最近的一枚在 $L_u$ 内，两份均保留 $L_u(g)$，得 $e$。
* 最近的一枚在 $L_i$ 内。用 $H(f)^2 L_i(f)\le 2 C_3(f)G_q(f,f)$、$L_i(g)^4\le H(g)G_q(g,g)$ 和 $L_i(g)\le L_i(f)$，得到
  $$
             H(f)L_i(g)\le H(f)^{3/5}
              [2 C_3(f)G_q(f,f)]^{1/5}
                 [H(g)G_q(g,g)]^{1/5}.
  $$
  三份都保留 $M_i L_u(f)$，用 Hölder。末份得 $(e^2\rho^6 Q)^{1/5}=\rho^{12/5}Q^{3/5}\lesssim e^{4/5}$。

以上三处的 $m$ 加权均值均为 $11/5$，故 (5) 成立。这里不能先把 $i$ 至每一窗标签的最短距离统一成一。

## 壳和

以下除去公共因子 $a_d$。置 $\sigma=3-11\lambda/5$，则 $\kappa\ge0$。对近盒，由 (5)，每档求和后，用
$$
 \begin{aligned}
       D^3 a_r a_D^{3/5}\theta_t^{11/5} e^{4/5}
          &= (a_r/a_D)t^3 a_t^{8/5}\theta_t^{11/5}
                                    \rho^{-3/5}Q^{-4/5}\\
          &\lesssim_* (a_r/a_D)t^\kappa\rho^{1/5}
              \le(a_r/a_D)D^\kappa .
 \end{aligned}
$$
若 $\lambda\le3/2$，则 $-3/10\le\sigma<0$，还可写为
$$
         (a_r/a_D)a_D^{-3/5} t^3 B_t^{11/5}
                    \rho^{-3/5}Q^{-7/5}
           \lesssim_* (a_r/a_D)a_D^{-3/5} D^\sigma ,
$$
因为 $t^\sigma\rho^{4/5}\le D^\sigma$。用 $a_r/a_D\lesssim D/r$，这两式分别给出 (1) 需要的上界。

在 $l>D$ 的一档内再按 $z$ 的二进档求和，每个 $z$ 档至多 $O(z^3)$ 个位置。此时
$$
            W_i(bF_i+U_i)
               \lesssim a_d a_z \min\{1,C a_r/a_l\}.
$$
确实两端到 $i$ 的距离至少一条不小于 $d/2$。对 $bF_i$，若 $|u-o|\ge d/2$ 则 $bF_i\lesssim a_d$。否则 $|w-o|\ge d/2$，在 $l\le |w-o|/4$ 时用 $W_i\lesssim a_d$、$bF_i\lesssim a_l$，在 $l>|w-o|/4$ 时仍有 $bF_i\lesssim a_l\lesssim a_d$。当 $l<r/4$ 时还有 $z=l$ 且左边至多 $C a_d a_r$。

将上述最小值暂放在外面，(4) 按位置合计后用
$$
 \begin{aligned}
     z^3 a_z a_l^{6/5}a_D^{-3/5}\theta_z^{11/5}
            &=z^3 a_z^{8/5}\theta_z^{11/5}
                           (a_l/a_z)^{3/5}(a_l/a_D)^{3/5}\\
            &\lesssim_* l^\kappa(a_l/a_D)^{3/5}.
 \end{aligned}
$$
在 $l\le r$ 时乘回最小值即得 $C_* r^\kappa(a_r/a_D)^{3/5}$。在 $l>r$ 时用 $a_l/a_r\lesssim r/l$，在 $\kappa\le3/5$ 即 $p\le3/2$ 时仍足够。

最后若 $\lambda\le3/2$，直接用
$$
        z^3a_z a_l^{6/5}\theta_z^{11/5}
          = z^3 B_z^{11/5}(a_l/a_z)^{6/5}
            \lesssim_* z^\sigma(z/l)^{6/5}
            \le l^\sigma .
$$
乘回最小值可将 $l^\sigma$ 换成 $C r^\sigma$，还原 $a_D^{-3/5}$ 即得第二种上界。各档数只计任给小幂。初始响应项 $a_r/a_D$ 在第二种上界内也可吸收，因为 $a_r/a_D\lesssim D/r$，$a_D\lesssim D^{-1}$ 且 $\sigma\ge-3/10$。这证明 (1)。
