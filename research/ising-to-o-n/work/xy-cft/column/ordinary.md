# 普通磁化率的一致回看给出单根命中的常数

**原格推导，待复核。** 三维最近邻铁磁 XY，取 $\beta_\chi$ 及零场自由态。写 $x_j=\log_2 X_{2^j}$，$A_L$ 为[单根命中的最小常数](height.md#带参数的纪录)，$q_t=b_t/g_t$ 为真二荷轴值平方根除以普通轴值。以下使用[三个超一次增长尺度上的时间比较 (3)](../twoleg/time.md#结论)，先列出准确形式。

固定 $0<\alpha<1/2$，写
$$
      E_\alpha=\{j\ge0:\ x_j-x_i\ge(1+\alpha)(j-i)
                                      \quad(0\le i\le j)\}.
$$
取 $s=2^k,t=2^j,h=2^i$，三个指标都在 $E_\alpha$，$h<t<s$。对任意固定的 $C_0$，可取 $B<\infty$、$\gamma=1/30$ 和充分大的固定 $L$，使当 $K=s/t$ 足够大时有
$$
 \begin{aligned}
      h\le sK^{-B},\quad q_h\le C_0 q_t
      \quad\Longrightarrow\quad
      A_L(s)\le\max\{C_K,\ K^{-\gamma} A_L(t)\} .
 \end{aligned}                                                       \tag{T}
$$
三个指标各自的普通回看直接给所引文 (1)，非二进位置用相邻二进半径和单调性补齐，故该文 (3) 给 (T)，$C_K=K^{D_0}$。下文只在固定有限多个三元倍率上使用。也允许将左侧的 $f\le\sqrt{u_s}$ 收紧为 $f\le c\sqrt{u_s}$，$c>0$ 固定，或将 $K^{-\gamma}$ 乘一个统一常数。这里 $u_s=X_s/s^3$。

## 结论

给定 $0<\eta\le1$，写
$$
     D_n^\eta=\max_{0\le i\le n}\big[(1+\eta)(n-i)-x_n+x_i\big].
$$
在 (T) 取 $\alpha=\eta/3$。则对任意固定 $L_0\ge10$、$c_1,c_2,C_*>0$、$\epsilon>0$，在 $c_1 2^n\le s\le c_2 2^n$ 有
$$
   \boxed{\quad
      \mu_{xh,h}\{\gamma\cap Q_s\ne\varnothing\}
         \lesssim 2^{\epsilon D_n^\eta}\, f\,G(x,F_s)/u_s,\qquad
             \max_{Q_{3s}}m_h\le f\le C_*\sqrt{u_s}.
   \quad}                                                           \tag{1}
$$
此式 $h$ 仍为非负场，完整倍率取 $L_0$。特别地，只要 $X_l/X_s\lesssim(l/s)^{1+\eta}$ 对全部 $l\le s$ 成立，就有统一常数。无需二荷磁化率历史或无高斯子列。证明参照[二荷增长纪录的后缀计数](../twoleg/density.md#每一段后缀都足够)，在时间法和损失法之间选取不同的大端。

## 一次荷比变化的显式代价

若 $h,t$ 的指标在 $E_\alpha$，由[普通到二荷](../winding/record.md#两方向的纪录传递)取固定 $3-\alpha<\rho<3$，它们是[两个二荷近纪录](pair.md)。若 $h/t\le1/1000$ 且 $q_h>C_0q_t$，取 $C_0$ 足够大，则
$$
             A_L(s')\le C\max\big\{(s'/t)^6,\,
                        (t/h)^{3/2}(s'/t)^{-1/6} A_L(t)\big\}
                               \qquad(s'/t\ge C).                   \tag{2}
$$
完整倍率 $L$ 可先取充分大且固定，$s'$ 不是纪录也可以。确实[小格内的损失](record.md#小格内的真损失)与[两尺度的使用](pair.md#两尺度的使用)只在最后一步付 $(h/t)^3$。固定的完整邻域只须包住 $t$ 尺度所需的大盒及各 $h$ 子格的完整倍数。前者可取大到直接包含后者。小格上的行和及二次矩都用各自的合格常数，所用远端条件取[跨档比较](../twoleg/jump.md#局部要求与结论)的固定常数。于是该文 (3) 的下界常数取 $c(h/t)^3$，只乘到末步 (9) 的左侧损失下界中。用该文二次的 Gram 下界，求平方根就得到 (2)。故 $C$ 与 $t/h$ 无关。

先定 $C_0$ 使这一步可用，再按 (T) 取 $B,\gamma$ 和充分大的 $L$。若时间法需收紧 $f$ 上限，在 $s$ 的固定二进大倍 $s^+=2^b s$ 用[网格覆盖 (2)](height.md#带参数的纪录)降到 $s$，$b$ 选到 $\sqrt{u_{s^+}}\le c\sqrt{u_s}$。因此 (T) 的结论可改为
$$
       \log_2 A_L(2^{k+b})\le
              \max\{C_{k-j}',\,\log_2 A_L(2^j)
                                  -\gamma(k-j)/2\}.                 \tag{3}
$$
只需 $k-j$ 足够大，常数还允许依赖 $k-i$。不需改变 $f$ 时取 $b=0$。$k\in E_\alpha$ 时 $D_{k+b}^\alpha\le (1+\alpha)b$，故从这一位置仍可用[区间小幂 (12)](height.md#从一个有普通历史的半径开始)。

## 每段后缀上有许多可起步的位置

先证 $n\in E_{2\alpha}$ 时 $a_n=\log_2 A_L(2^n)$ 一致有界。令 $E=E_\alpha$。对全部 $0\le l<n$，
$$
                 |E\cap(l,n]|\ge c_\alpha(n-l).                    \tag{4}
$$
因为 $x_j-(1+\alpha)j$ 的历史最大值从 $l$ 到 $n$ 至少增加 $\alpha(n-l)$，单步增量有绝对上界。下取大整数 $M$，若干固定倍数**先于** $M$ 选定。

对一个起点 $j\in E$，要求存在三个附加指标 $k,i,k'\in E$，满足
$$
 \begin{gathered}
      M\le k-j\le C_1 M,\qquad
      B C_1 M\le j-i\le C_2 M,\qquad
      C_3 M\le k'-j\le C_4 M .                                    \tag{5}
 \end{gathered}
$$
可把 $B$ 增大成大于一的整数。先依 $c_\alpha$ 取 $C_1$ 充分大，继而取 $C_2$ 相对于 $B C_1$ 充分大，取 $C_3>30C_2$，最后再取 $C_4$ 相对于 $C_3$ 充分大。常数都可取整数。满足 (5) 的起点集合 $E'$ 在每个后缀仍有
$$
                   |E'\cap(l,n]|\ge c'(n-l)-C' M .
                                                                    \tag{6}
$$
确实把该段的 $E$ 指标递增排好。要求后方有一个间隔在 $[aM,b'M]$ 的指标时，只看往后第 $aM$ 个即可。间隔之和至多 $aM(n-l)$，因为每处基本间隔至多被算 $aM$ 次。故失败数至多 $aM+(a/b')(n-l)$。往前同理。对三项分别应用，选各比例小于 $c_\alpha/6$ 即可保留 $c'=c_\alpha/2$。计数时只使用段内的指标，因而 (6) 也适用于预先按全体指标定义的 $E'$。

固定每个 $j\in E'$ 的一组见证。取 $M$ 充分大。若 $q_{2^i}\le C_0 q_{2^j}$，由 (5) 可用 (3)，令 $z_j=k+b$。否则用 (2)，令 $z_j=k'$。因 $C_3>30C_2$，当 $M$ 足够大时有
$$
   \begin{gathered}
     j+M\le z_j\le j+D M,\qquad D_{z_j}^\alpha\le(1+\alpha)b ,\\
     a_{z_j}\le\max\{C_M,\ a_j-\kappa M\}.                          \tag{7}
   \end{gathered}
$$
这里 $D$ 与 $\kappa>0$ 独立于 $M$，可取 $D=C_4+b+1$，$\kappa=\min(\gamma/2,1/20)$。只取 $j\ge j_*(M)$，使所有有限组倍率都超过半径门槛。注意 $C_M$ 可以任意大，只要在固定 $M$ 后统一有限。第二行的对数减量随 $M$ 增长，这将用来吸收走到下一段以前的固定费用。

## 付清空档

由[区间小幂](height.md#从一个有普通历史的半径开始)，从任一 (7) 的末位置到任意 $w\ge z_j$ 有
$$
                a_w\le a_{z_j}+C_\theta+\theta(w-z_j),             \tag{8}
$$
其中 $C_\theta$ 不依赖 $M$。倒选不交段。令 $r_0=n$，取 $r_i$ 为满足 $j_*(M)\le r_i\le r_{i-1}-DM$ 的最大 $E'$ 指标，直至无可取者，末项为 $r_J$。对每个已有的 $r_i$，
$$
              c'(n-r_i)\le C'M+i D M .                             \tag{9}
$$
因为 $(r_i,n]$ 内的每个候选都位于某个 $(r_h-DM,r_h]$，$0\le h<i$。同样在终止时，从 $j_*(M)$ 到 $n$ 的候选都只可能位于前 $J$ 个这样的段中。若 $E'$ 在 $j_*(M)$ 以后非空，$r_J$ 不超过其中首个指标加 $DM$。若无此候选，则由 (6) 可知 $E_{2\alpha}$ 有界。

先选 $\theta>0$ 使 $\theta D/c'<\kappa/4$，再定 $M$ 充分大使 $C_\theta<\kappa M/4$。对每个 $i\ge1$，(7)–(8) 给
$$
 a_{r_{i-1}}\le
       \max\{C_M,\ a_{r_i}-\kappa M\}
                           +C_\theta+\theta(r_{i-1}-z_{r_i}).
$$
从 $n$ 倒退展开。若在第 $i$ 段用 $C_M$ 停下，费用至多
$$
       C_M-(i-1)\kappa M+i C_\theta+\theta(n-r_i)
                                 \le C_M+\kappa M+\theta C'M/c'.
$$
由 (9) 得最后一步。若直至最后仍用减量，则只把上式的 $C_M$ 换成有界半径的 $a_{r_J}$。这证明 $n\in E_{2\alpha}$ 的一致界。

## 允许违反回看

给定 (1) 的 $s$，固定 $b_0$ 充分大使 $2^{n-b_0}$ 处可用[网格覆盖](height.md#带参数的纪录)，且 $C_*\sqrt{u_s}\le\sqrt{u_{2^{n-b_0}}}$。有界半径可直接首入。令 $j\le n-b_0$ 为 $x_i-(1+2\alpha)i$ 在 $0\le i\le n-b_0$ 的最大点，则 $j\in E_{2\alpha}$，且
$$
       \alpha(n-b_0-j)\le D_{n-b_0}^\eta
                            \le D_n^\eta+C b_0 .
$$
由 $a_j$ 一致有界和 (8) 的原区间结论，从 $j$ 到 $n-b_0$ 取 $\theta=\alpha\epsilon$。再用固定倍率覆盖到 $s$，即可得 (1)。
