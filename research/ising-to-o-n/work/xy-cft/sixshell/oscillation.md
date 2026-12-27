# 在两代输入的条件律中保留一个可调方向

**单次转移的有限表推导，待复核。** 接[外端导数 (3)–(6)](response.md#对一个分支的两次转移)和[两代输入的私有核](../leaf/stage.md#条件核有共同正底)。不另加可读的随机数。在一只激活的母格中，保持其两代输入在给定当前前缀下的真实条件律，只改正参考的对应整表。此前的若干前缀看不到改动，整表上的真实与参考之比可有确定的振幅。给出一次校正所用的两条条件矩。全程保留外端 $Z$，为简化记号，将它写入 $B$。

## 一组条件与结论

给定 $B$，令 $U$ 为某只母格新激活的报告，$W$ 为其两代输入。抵达 $W$ 时其余先决的外部读数记为 $V$；凡同母格的后续实验及其子格私有实验，一律另记 $V_{\rm loc}$。置
$$
                G=(B,V,W,U,V_{\rm loc}).
$$
给定 $B,V,W$ 后，$P,D,\Pi$ 上的 $(U,V_{\rm loc})$ 均由同一私有核生成，其中 $U$ 的边缘为 $L(u\mid W,B)$。$P,\Pi$ 在所用记录上互相支配，$D$ 只支在这些记录上。写
$$
                R_A=\frac{dP_A}{d\Pi_A},\qquad R_G=R_{BVW}.
$$
这个记号与[外端导数](response.md#外端与分数)一致地把 $Z$ 计入了比值。

允许另给一份真实隐藏资料 $\xi$，例如包围本格的真壁及其外部记录。要求给定 $B,V,W,\xi$ 后，$U$ 的真实核仍为 $L$。设 $W$ 的有限值域大小为 $N\ge2$，并且
$$
             \mu_w=P(W=w\mid B,V,\xi)\ge c_0>0 .
$$
对于仅涉及母格外部的 $\xi,V$，母格内只有已给前缀时，在孙格再留一层输入即可由[两代输入的正底](../leaf/hidden.md#改动一只格的真实条件律)保证。若 $\xi$ 给出了本地未公开的祖先私有数，则上述假设需另验。

可以将 $\Pi$ 在给定 $B,V$ 后的 $W$ 律改为另一份严格正的概率，后续 $(U,V_{\rm loc})$ 仍按同一私有核产生。记新参考为 $\widehat\Pi$，相应密度比写 $\widehat R$。具有以下性质。

* 在 $B,V,U$ 上及[下节所列的早期前缀](#早期前缀上的零方向)上，$\widehat\Pi$ 与 $\Pi$ 一致。
* 在完整的 $G$ 上有
$$
             \widehat R_G\le R_G+C\max(R_{BV},R_B).                \tag{1}
$$
  原来有任意固定正阶矩时，新比值也有同一阶矩，常数只依赖 $N,c_0$ 及该阶。
* 有一枚 $\delta=\delta(B,V,\xi,W)$，不使用 $U$ 和 $V_{\rm loc}$，满足
$$
       \boxed{\quad
       |\delta|\le C,\qquad
       E_P[\delta\mid B,V,\xi]=0,\qquad
       E_P[\delta\widehat R_G\mid B,V,\xi]=R_B .
        \quad}                                                     \tag{2}
$$
  右边不留对外壁、$V$ 或其它隐藏资料的依赖。无需对 $R_{BV}/R_B$ 取一致的正下界，也不要求 $\Pi$ 在每个 $W$ 上预先有共同正底。

## 早期前缀上的零方向

按[报告树](../leaf/stage.md#报告树)，有 $M=b^3$ 只子格。以 $w=(w_c)_{1\le c\le M}$ 表示孙表，每个 $w_c\in\mathcal L^M$。子格字母 $A_c\in\mathcal L$ 由 $K(A_c\mid w_c)$ 产生。当前母格已知前缀为 $z$，包括母格原有的零档，或在初始转移时为空。给定 $A$ 后此前缀的似然写 $J(z\mid A)$。令
$$
       j_z(w)=\sum_A J(z\mid A)\prod_c K(A_c\mid w_c)>0.
$$
固定菜单用到 $|\mathcal L|\ge2$ 及 $M>1$。每一子格可取一个非零实向量 $d_c$ 满足
$$
         \sum_{w_c} K(a\mid w_c)d_c(w_c)=0
                         \quad(a\in\mathcal L),
$$
因为列数 $|\mathcal L|^M$ 大于行数。置
$$
                       d(w)= j_z(w)\prod_c d_c(w_c) .
$$
$d$ 非零且两号都有。将 $d$ 接上给定 $w,z$ 后的本地私有实验，只要所看的前缀中还有至少一只子格在给出 $A_c$ 之后未加任何子格内新读数，所得有号质量即恒为零。事实上将本格整份实验、全部 $A$ 都补出。此前缀的归一分母 $j_z(w)$ 与 $d$ 中的同一量相消。尚未增读的那只子格只剩 $K(A_c\mid w_c)d_c(w_c)$，逐 $w_c$ 求和得零。遗漏的本格实验和 $A$ 随后求和即可。特别是只保留 $U$ 的每个取值均得零，对全部资料求和给 $\sum_w d(w)=0$。

这个零方向对固定的 $B,V$ 可乘任意实标量，因 $V$ 在本格外，不改变本地私有实验。故在这些前缀上可连同 $V$ 的全部或部分一起保持旧边缘。这里所说的前缀是一个给定的合法本地树段，不能按尚未读出的子格资料决定哪些子格已给。

## 使两个原子上的密度比有间距

在每个 $B,V$ 上记
$$
          p_w=P(W=w\mid B,V),\qquad
          \rho_w=\Pi(W=w\mid B,V),\qquad
          \gamma=\gamma_0\min(1,R_{BV}/R_B).
$$
选 $0<\gamma_0<c_0/(4N)$。若某个 $\rho_w\le\gamma$，直接令 $\widehat\rho=\rho$。否则令
$$
          t=\min_{d(w)<0}\frac{\rho_w-\gamma}{-d(w)},\qquad
                            \widehat\rho=\rho+t d .
$$
前节已说明总和与所需边缘不变。后一情形所有新质量至少为 $\gamma$。故 $\widehat R_G=R_{BV}p_W/\widehat\rho_W$ 在后一情形不超过 $\gamma_0^{-1}\max(R_{BV},R_B)$，前一情形仍是原 $R_G$，即 (1)。对任何 $p>0$ 及 $A\subseteq G$，有 $R_A^{-1}=E_P[R_G^{-1}\mid A]$，故 $E_P R_A^p\le E_P R_G^p$，给出矩的结论。

两种情形都可取 $w^0,w^1$ 使 $\widehat\rho_{w^0}\le\gamma$，$\widehat\rho_{w^1}\ge1/N$，固定同值时的顺序。记
$$
          r_j=R_{BV}\frac{p_{w^j}}{\widehat\rho_{w^j}},\qquad j=0,1.
$$
由 $p_{w^0}\ge c_0$，$r_0\ge4N\max(R_{BV},R_B)$，而 $r_1\le N R_{BV}$。因此
$$
          \delta=\frac{R_B}{r_0-r_1}
                \left(\frac{\mathbf1_{\{W=w^0\}}}{\mu_{w^0}}
                        -\frac{\mathbf1_{\{W=w^1\}}}{\mu_{w^1}}\right)
$$
具有固定上界。给定 $B,V,\xi$ 后两项分别求和就得到 (2)。$w^0,w^1$ 及 $r_0,r_1$ 只按 $B,V$ 选取。

## 校正一次转移

对任一给定 $B$ 后总和为零的向量 $s(u,B)$，记
$$
             a=\frac{\delta\,s(U,B)}{L(U\mid W,B)},\qquad
             m_u=P(U=u\mid B,V,\xi),\qquad
             p_u=P(U=u\mid B).
$$
由正底及 (2)，有
$$
 \begin{aligned}
       |a|&\le C\kappa_*^{-1}\max_u|s(u,B)|,\qquad
       E_P[a\mid B,V,W,\xi]=0,\\
       E_P[a\mid B,V,\xi,U]&=0,\qquad
       E_P[a\widehat R_G\mid B,V,\xi,U]
                                    = R_B\,s(U,B)/m_U ,\\
       E_P[a\widehat R_G\mid B,U]&=R_B\,s(U,B)/p_U .
 \end{aligned}                                                      \tag{3}
$$
第一行在给定 $W$ 后按 $U$ 求和。第二行按 $W$ 的后验 $L_U\mu_w/m_U$ 积分。最后一行再按 $V,\xi$ 积分。这里即使 $U$ 生成后还在本地给出同胞其它报告，$\widehat R_G$ 已抹去全部相关私有数，故第二行的积分只用 $L$。

于是可将[一次转移 (3)](response.md#对一个分支的两次转移)的 $h$ 换为 $h+a$，在改过的参考上保持该式。事实上给了 $B,V,W,\xi$ 时 $G$ 上的两枚分数都不读 $U$，而在 $B,U$ 上两枚分数只读 $B,U$。由 (3) 两种配对均为零。如果需要在 $B,U$ 上把 $E_P[h\widehat R_G\mid B,U]$ 改动 $q(U,B)$，其中 $\sum_u p_u q(u,B)=0$，则取 $s(u,B)=p_u q(u,B)/R_B$。上确界只按 $\max|q|/R_B$ 收费。

另一项用途是考察已离开本格且只用 $B,V,\xi,U$ 的配对。加 $a$ 本身没有影响；加 $a\widehat R_G$ 时则留下 (3) 第二行。有本地自由预测 $\nu_u$ 时，可再写
$$
          \frac{R_B s(U,B)}{m_U}
             =\frac{R_B s(U,B)}{\nu_U}
               + R_B s(U,B)\frac{\nu_U-m_U}{m_U\nu_U}.              \tag{4}
$$
后一项模至多 $C R_B\max|s|\,\|m-\nu\|_1$，且 $\|m-\nu\|_1$ 是[真实壁上的本地量](../leaf/hidden.md#当前真实壁上的乘子)。这里须取 $\xi$ 含有分隔真壁且其余资料全在外面，壁内已读资料在 $B$ 中。前项只读 $B,U$，故遇到新外侧的**已居中**增量即消失。遇到 $\Delta_j$ 时仍有[外端误差 (6)](response.md#转换到一枚增量)。

本页没有证明 $\max |q|/R_B$ 在长路径上一直保留此前的全部真实小量。也没有把对整份 $W$ 的扰动当成后续每一只子格的原有私有核。若在最后一只子格新开以后还有转移，它可能看见已改变的边缘；须再验证私有核条件与不同分支的相容性。上面的固定倍矩损失也是一次的，未令所有分支共用一张改表。
