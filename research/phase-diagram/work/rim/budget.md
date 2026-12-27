# 只在接线分位数的倒数处取矩

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，取[标准柱曲率 H](../../../ising-to-o-n/work/xy-cft/operator/uniform.md)和[真实整层的几何分层预测](../centerstep/geometric.md#可增长的预测阶数)。用 $\pi$ 表全格自由参考，$Q_l$ 为半径 $l$ 的立方盒，$S_l=\partial Q_l$。沿用[单色接线 (1)–(2)](../centerstep/quantile.md#单尺度结论)的
$$
       d_i=X_i^2,\qquad
       j_l=\operatorname{arctanh}\langle\sigma_{Q_l}\sigma_{S_{4l}}\rangle,
            \qquad M_l(t)=\pi(e^{t j_l}).
$$
在 $Q_{4l}$ 上按真实 $d$ 取零场 Ising，边强 $\beta_\chi\sqrt{d_i d_j}$，两端各自接线。$Y$ 是与 $X$ 正交的实坐标。

## 结论

固定 $0<\theta<1/3$。有只依赖 $\theta$ 及模型的 $\delta>0$，以下逐个整数 $L$ 取
$$
     b=b_L(\theta)=\min\{t\ge1:
               \max_{L^\theta\le l\le L}\pi(j_l>t)\le\delta\}.
$$
对 $1\le r<L$ 置 $M=L/r$，令 $\lambda$ 为给定 $S_L$ 任意确定角表 $y$ 后的 $Q_r$ 律，$\pi_r$ 为原边缘。对[预测的幂](../centerstep/geometric.md#可增长的预测阶数) $\alpha>1/2$ 和任意 $\epsilon>0$，有
$$
 \boxed{\quad
     \sup_y \|\lambda-\pi_r\|_{\rm TV}
         \le C_{\theta,\epsilon}
                  M^{-\alpha+\epsilon}
                    \exp\{ C_{\theta,\epsilon} b^2/(1+\log M)^2\} .
        \quad}                                                       \tag{1}
$$
若左边换为 $\sup_y\|\lambda-\mathcal A\lambda\|_{\rm TV}$，$\mathcal A$ 为立方群平均，则幂 $\alpha$ 可取 $3/2$。对任意边界混合仍然成立。特别地，若有异于 $\pi$ 的任意 Gibbs 态，则在**每个**充分大的 $L$ 上，
$$
 \boxed{\qquad
                 b_L(\theta)\ \gtrsim_{\eta,\theta}\
                                  (\log L)^{3/2}.
       \qquad}                                                       \tag{2}
$$
因此[重复穿越 (10)](../boundarylift/repeat.md#真实反例所需的重复次数)中的 $m$ 可取 $\lceil\exp(c(\log L)^{3/2})\rceil$，大于 $L$ 的任何固定次幂。这两种重复试验都只在普通自由图上做。

主要区别在于[跨环比较 (3)](../centerstep/annulus.md#多层的大似然)对各层实际只须用 $1/(C b)$ 阶的反向密度比矩。各层事件在普通图上的概率也只保留 $1/(C b)$ 次幂，选用 $C_p b$ 层后即足够递推。在对数半径上取层，使每次递推的总几何费用由 $O_p(b^3)$ 降至 $O_p(b+b^3/(\log M)^2)$。

## 可用的单盒矩

任取固定 $3\theta<\sigma<1$，选 $\nu<1$ 满足 $\sigma\nu>\theta(2+\nu)$。则
$$
               \sup_{L^\sigma\le l\le L}\log M_l(1/b)\le C_\theta .
                                                                    \tag{3}
$$
这里及下文可先依 $\theta$ 固定 $\sigma$，略去常数对 $\sigma$ 的依赖。正是[晚尺度的分位数递推](../centerstep/quantile.md#可以排除只有很早的尺度贡献分位数)在末步把矩阶升回常数以前的估计。简述其使用。取大常数整数 $m_0$ 使该文递推 (6) 中的 $B(200m_0)^\nu/m_0\le1/2$，用
$$
      s_l=b^{-1}\min\{1,(l/L^\sigma)^\nu\}.
$$
$l\le200m_0 L^\theta$ 由确定割界 $j_l\le C l^2$ 得 $s_l j_l=O(1)$。较大时取 $l'=\lfloor l/(100m_0)\rfloor$，$B s_l/m_0\le s_{l'}/2$。若 $\log M_{l'}(s_{l'})\le D_0$，则
$$
     M_{l'}(B s_l/m_0)\le e^{1/2}+\sqrt{\delta e^{D_0}} .
$$
先选 $D_0$ 大于起步界和 $A m_0^3(1+\log3)$，再选 $\delta\le e^{-D_0}$，其中 $A$ 是同一递推的常数，即可归纳。固定有限批小 $L$ 直接放入常数。由 (3) 得全格及有余量的壳所需的实际小阶矩。

## 让每层只付一次自由参考的费用

取 $k$ 道互离的立方环 $P_i$，其半径 $u_i$ 不超过 $L$，厚度 $h_i\le u_i/4$，令 $T_i$ 为各自中央一层。要求 $h_i\ge C_0 L^\sigma$，$C_0$ 足够大。置 $n_i=(u_i/h_i)^2$。则对任意只读 $T_i$ 的事件 $E_i$ 有
$$
 \boxed{\quad
   \pi\big(\bigcap_{i=1}^k E_i\big)
        \le \exp(C\sum_i n_i)
               \prod_{i=1}^k \pi(E_i)^{c/b}.
        \quad}                                                       \tag{4}
$$
常数不读 $k$、$b$ 及厚度比。按[同时切出 (5)](../centerstep/quantile.md#固定小盒尺度累加全部层)的联合密度上盖，先将各层分开至各自所在的自由环 $\rho_i$，只付 $\exp(C\sum n_i)$。具体在各个 $P_i$ 的外缘删开，正向删边的端点曲率按直径 $c h_i$ 分片，每片用 H。

在 $P_i$ 的中央一半 $U_i$ 给出 $Y$ 真值，还在 $T_i$ 上给足全部角。记这份记录的密度比为 $q_i=d\rho_i/d\pi$。按[跨环比较](../centerstep/annulus.md#多层的大似然)，
$$
     \log q_i\le C n_i+4(J_{i,+}+J_{i,-}).
$$
第一项是 $Y_{U_i}$ 的对数密度比绝对上界，后两项是 $T_i$ 两侧分隔带的冻结 $X$ 号接线，各带宽度和离 $U_i$ 端面的余量均为 $c h_i$ 阶。将各接线按[两种分片 (3)–(4)](../centerstep/quantile.md#两种分片)上盖为 $C n_i$ 只同尺度小盒接线之和。所读的 $d$ 全在 $U_i$，小盒半径在 $[L^\sigma,L]$ 内，八倍盒可染为固定类，类内互离。于是对 $s=c_1/b$，$c_1>0$ 足够小，
$$
   \log\rho_i(q_i^s)
       \le C s n_i+\log\rho_i\exp(4s(J_{i,+}+J_{i,-}))
       \le C n_i .
$$
最后一步先用**只读 $Y_{U_i}$** 的比较换至 $\pi$，再用 (3) 和同类盒的联合矩界。这一步避免对 $\pi$ 读 $q_i^{1+s}$ 时让接线也随之升阶。故 $\rho_i(E_i)\le e^{C n_i}\pi(E_i)^{s/(1+s)}$，证得 (4)。


## 两个半径间的高阶似然

固定 $\sigma<\sigma'<1,\ 1\le b\le(\log L)^2$。按递增或递减次序选两不同的半径 $a,c\in[L^{\sigma'},L]$，令 $W=|\log(c/a)|\ge c_2>0$。在 $S_c$ 给任意真角后考察 $S_a$。写 $f_a$ 为该图在 $S_a$ 上相对 $\pi$ 的密度。对任意固定 $p\ge2$，
$$
 \boxed{\quad
         \log\pi(f_a^p)
              \le C_{p,\theta,\sigma',c_2}
                              (b+b^3/W^2).
       \quad}                                                       \tag{5}
$$
在 $c$ 更远的一侧给任意角表也可，只需先混合 $S_c$ 角表。$a<c$ 时 $S_a$ 还能换成 $Q_a$，$a>c$ 时换成 $S_a$ 连同整个外部。极限只在公共恢复核上取。

具体地，从 $a$ 向 $c$ 逐层增加记录。写 $\mu$ 为实际给定后的律，逐时刻的似然为 $f_t$，只读当前层，$A(t)=\log\pi(f_t^p)$。这与[原格两向记录](../centerstep/annulus.md#正反两种记录)相同。离 $c$ 还隔一层时总有 $A(t)\le C_p L^2$，由有限能量。取 $t<t'$ 表示次序，不指半径数值。若这两时刻的对数半径相差 $w$，中间可等对数间距放 $k=\lceil C_p' b\rceil$ 道环，各取格宽
$$
       h_i\asymp u_i\min(1,w/k)
$$
并在两侧留同阶的空带。下文所用的 $w\ge c_3/(\log L)^2$，故 $L$ 足够大时可以取整且满足 (4) 的要求。

若 $f_t\ge z\ge1$，则在 $\mu$ 下给定已读资料，至少以概率 $1/2$ 后续直至 $t'$ 皆有 $f\ge z/2$，由 $1/f$ 为正鞅。以 $E_i$ 表各 $T_i$ 的对应事件，$\pi(E_i)\le2/z$。Hölder 和 (4) 给
$$
  \mu(f_t\ge z)\le
    2\exp\{A(t')/p+C k(1+k^2/w^2)\}
                       (2/z)^{(1-1/p)c k/b}.
$$
选 $C'_p$ 足够大使尾幂至少为 $p$。在 $\mu$ 下积分至 $p-1$ 阶得
$$
             A(t)\le A(t')/p+C_p(b+b^3/w^2).                       \tag{6}
$$

从 $a$ 出发依次取对数宽度 $W/[2(j+1)^2]$，$0\le j\le \lceil C_4\log L\rceil$，固定 $C_4$ 使 $p^{-C_4\log L}L^2\le1$。累计宽度小于 $W$，末段仍留固定比例。令各累计半径就近取整，实际各宽度改动为 $O(L^{-\sigma'})$，不改 (6) 的费用阶。代入 (6)，末次只用粗界，$\sum_{j\ge0} p^{-j}(j+1)^4<\infty$，即得 (5)。

## 两次实际比较

先证 (1)。可取 $\epsilon$ 充分小，$M$ 充分大，其余由全变差不超过一。可设 $b\le(1+\log M)^{3/2}$，否则 (1) 右端放大常数已超过一。取充分小的固定 $\tau>0$，在 $v=\lfloor L/M^\tau\rfloor$ 分开，保证 $v\ge L^{\sigma'}$ 及 $(1-\tau)\alpha>\alpha-\epsilon/4$。先在 $S_L$ 给定任意 $y$，所得 $S_v$ 密度 $f_v$ 按 (5) 取 $p=2$，用其均值一作对数凸插值，对于整数 $m\ge2$，
$$
       \|f_v\|_{m/(m-1)}
              \le \exp\{C_{\theta,\epsilon}(b+b^3/\log^2 M)/m\}.
$$
再按实际整层的 Markov 性补回 $Q_r$，在 $\pi$ 下用[增长阶数的整盒预测 (1)](../centerstep/geometric.md#可增长的预测阶数)和 Hölder，得
$$
   \|\lambda-\pi_r\|_{\rm TV}
      \le C_{\theta,\epsilon}\,
           M^{-\alpha+\epsilon/2}m^C
             \exp\left\{C_{\theta,\epsilon}
                  \left(\frac{b+b^3/\log^2 M}{m}
                          +\frac{m^2}{\log^2 M}\right)\right\}.
$$
取 $m=\max(2,\lceil b\rceil)$。因 $b$ 的限制，实际预测阶数在所引范围内，$m^C$ 也可用剩余距离幂吸收，遂得 (1)。两步中的截面可用某个选定角的条件核的连续版本，故逐 $y$ 成立。立方群相减在末层照用另一预测即可。固定有差异的局部窗，任意 Gibbs 态可按 DLR 在 $S_L$ 上混合，(1) 直接给 (2)。[重复试验 (9)](../boundarylift/repeat.md#撤去两道大接线)的指标只由 $t$ 及固定正质量门槛决定，取 $t\asymp(\log L)^{3/2}$ 就得开头的重复次数。

再记 $K_{r,L}(x,y)$ 为两层真角的联合密度除以两个真实边缘密度的积，令 $M_1=L/\max(r,\lceil L^{\sigma'}\rceil)$。对任何 $\epsilon>0$，有
$$
   \boxed{\quad
      \sup_{x,y}|K_{r,L}(x,y)-1|
             \le C_{\theta,\epsilon} M_1^{-\alpha+\epsilon}
                  \exp\{C_{\theta,\epsilon}
                                (b+b^3/(1+\log M_1)^2)\}.
          \quad}                                                      \tag{7}
$$
这里另要求 $M_1$ 超过仅依赖于 $\epsilon,\theta,\sigma'$ 的固定数，且 $b\le(\log L)^2$。在 $r\ge L^{\sigma'}$ 时取
$u=\lceil r M^\tau\rceil,\ v=\lfloor L/M^\tau\rfloor$。在两头用 (5) 控制 $F=K_{r,u}(x,\cdot)$、$G=K_{v,L}(\cdot,y)$ 的 $p$ 阶矩，$K_{r,L}=\pi(FG)$。按[跨环](../centerstep/annulus.md#跨环)将 $F$ 截在 $(v/u)^{2\alpha/p}$，有界部分用整层预测，余项用 $p$ 阶矩，得额外距离幂 $(v/u)^{-\alpha(1-2/p)}$。取 $\tau$ 充分小、$p$ 充分大，得到 (7) 于上述 $r$。在 $r<L^{\sigma'}$ 时不能直接在 $r$ 端使用 (5)。此时将 $r$ 先扩至 $\lceil L^{\sigma'}\rceil$，由层核的 Markov 合成，左边不增加到超过扩大后的上确界。若只关心固定 $r$，则从 (1) 用内端有限能量放大还可直接保留所有 $M=L/r$，代价 $C e^{C r^2}$ 乘 (1) 的右端。
