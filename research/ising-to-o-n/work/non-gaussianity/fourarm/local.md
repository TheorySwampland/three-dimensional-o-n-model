# 缩近负磁窗后去掉四阶亏损

**研究推导，待复核。** 沿用[两份小集估计](level.md)的三维自由 XY、W、无纯接触、有限改图与记号。$A$ 衡量两枚弱端向 $D$ 中两枚普通磁端的共同响应，$H$ 是同点二荷响应，$B$ 是连接两枚弱端的普通桥实际到达 $D$ 的质量。以下不要求改图上的普通磁窗四阶亏损达到任何精度。

设顶层满足 $b_l\lesssim(r/l)^\rho b_r$ 对全部 $l\le r$，$3/2<\rho<3$。任取
$$
                 0<\theta<(3-\rho)/\rho,\qquad \epsilon>0 .
$$
有常数 $c_0>0$ 和 $C_{\theta,\epsilon}<\infty$，对全部 $1\le K\le c_0r$，
$$
       \boxed{\qquad
          H\le C_{\theta,\epsilon}
                       \big(K^{1+\epsilon} A+K^{-\theta} B\big) .
         \qquad}                                                    \tag{1}
$$
在普通上纪录可取任意 $0<\theta<1$。这个版本与[保留亏损 (1)](level.md#有限图结论)互补，代价是 $A$ 前面的幂。它在给定历史上就是有限图不等式，允许 $K$ 随格距变化。

## 两个磁窗不相同的交错

取总质量一的平窗 $f=n^{-1}\mathbf1_D$，令 $M_f=\sum f_a z_a$。普通二点记为 $F_{ab}=G^J_{ab}$，$H_x(a,b)=C_J(2x-a-b)$。下标 $f,k$ 表以相应权重求和。置
$$
            h=F_{w_1 f},\qquad a_x=H_x(w_1,w_2),\qquad
            R_x=\frac{H_x(w_1,f)}{b_r h} .
$$
$h=0$ 时结论直接成立。将 $D$ 分成边长约 $l$ 的格胞 $V$，其中 $l\le r$，边长允许相差一格。对 $x\in V$ 取 $k$ 为 $V$ 中的均匀概率窗。写
$$
 \begin{aligned}
     p_x&=H_x(w_1,k),\\
     u_x&=\tfrac12\langle z_x^2\bar z_{w_1}M_f\bar M_k^2\rangle_J,\\
     v_x&=\langle z_x^2\bar z_{w_1}\bar z_{w_2}M_f\bar M_k\rangle_J .
 \end{aligned}
$$
[单根插入的实部比较 (3)](insert.md#一个点上的系数)用 $sM_f+t\bar M_k$ 原样成立，在两边减去相同的直接项给出
$$
    a_x\big(u_x-p_x F_{fk}\big)\le
                     p_x\big(v_x-a_x F_{fk}\big) .
                                                                    \tag{2}
$$
与[实际时间切口 (4)](insert.md#一个点上的系数)相同，
$$
        v_x-a_x F_{fk}
           \le \frac{2}{n|V|}\int_{\{a\in V\}}\Theta_x\,d\Pi .      \tag{3}
$$
这里在 $\Pi$ 中将带 $\bar M_k$ 的链反向接回，把该链的内端标为 $a$。为精确起见，带标记的链是通向 $a$ 的那条，两种弱端选择都已包括。把其时间放大到两条时间之和得到 (3)。

另有不涉及时间矩的下界
$$
               u_x\ge \tfrac12 h H_x(k,k)- F_{w_1 k} H_x(f,k).
                                                                    \tag{4}
$$
事实上在 $C_J(2x-i-j)$ 与 $C_J(b-w_1)$ 上用 Ginibre 得到两种符号之和至少为两项乘积的二倍。对含 $+w_1-b$ 的那项，按从 $w_1$ 出发的一条链分解，它至多为
$$
   F_{w_1 b}H_x(i,j)+F_{w_1 i}H_x(b,j)+F_{w_1 j}H_x(b,i).
$$
每次在余图用 Ginibre 恢复三点。对 $b$ 用 $f$、对 $i,j$ 用 $k$ 求和后即为 (4)。

## 近窗不放大单弱端的相对峰值

有
$$
 \begin{gathered}
    F_{xf}\asymp g_r,\qquad F_{fk}\lesssim g_r,\qquad
    F_{xk}\lesssim g_l,\qquad
   H_x(k,k)\gtrsim b_l g_l,\qquad H_x(f,k)\lesssim b_l g_r,\\
             F_{w_1 k}+F_{w_1 x}+p_x/b_l\lesssim h R_x .            \tag{5}
 \end{gathered}
$$
第一行的同号近窗下界见[固定点 (6)](insert.md#近链在固定点的标记量)，换成概率窗后多出 $g_l$。混合窗上界按[短腿估计](../clock/dipole.md#格点输入)分近远。若 $k$ 腿较近，按其距离求和至多 $C l^3 b_l$，$f$ 腿行和至多 $C n g_r$。若 $f$ 腿较近，两腿都在 $O(l)$ 内，按同一估计付 $C l^6 b_l g_l$，除以 $n|V|$ 后仍够，因为 $l^3 g_l\lesssim n g_r$。重合点按零距离取权一。

再用[同号三角式](../../large-charge/collisionlimit.md#两条格点比较)，
$$
   H_x(f,f)F_{w_1 x}\le 2H_x(w_1,f)F_{xf},\qquad
   p_x F_{xf}\le H_x(w_1,f) F_{xk}+ F_{w_1 x} H_x(f,k).
$$
用 $H_x(f,f)\gtrsim b_r g_r$ 及[荷比比较](../spectrum/transfer.md#普通二点与荷二的区间比较) $q_r\lesssim q_l$，得到第二行的后两项。第一项由[任意外端的内盒平均值下界](../interior/trial.md#一条相反方向的平均值不等式)得 $F_{w_1 k}\lesssim F_{w_1 x}$。该证明只要 $V$ 内二点具有下界且各端点有行和上界，允许外端在紧邻的位置。

取大的固定 $C_1$，令 $l=\lfloor r/(C_1K)\rfloor$，并取 $c_0$ 小到 $l$ 充分大。由[滑动红外](../../continuity/prediction.md#逐点的尺度比较)，$g_l/g_r\gtrsim r/l$。故在 $R_x\le K$ 的点，由 (4)、(5)
$$
              u_x-p_x F_{fk}\gtrsim b_l g_l h .
$$
(2)、(3) 随即给
$$
              a_x\lesssim
               \frac{K}{g_l n l^3}\int_{\{a\in V\}}\Theta_x\,d\Pi .
                                                                    \tag{6}
$$

## 内端附近的时间

对固定 $\xi>0$ 和充分大的奇数 $p$ 有
$$
       \frac1{n^2g_r}
         \sum_V\int_{\{a\in V\}}\Theta_V\,d\Pi
         \lesssim_{p,\xi} m_l(r/l)^\xi A^{1-1/p}(A+H)^{1/p}.       \tag{7}
$$
具体地，[两枚弱端的分格估计](pair.md#合并两种时间)从边长 $l$ 的每个格胞开始，仍用 $D$ 上的全部终端及已得的 $Z\lesssim A+H$，给出
$$
      \frac1{n^2g_r}\sum_V\int\Theta_V^p\,d\Pi
          \lesssim_p (r/l)^{15} m_l^p (A+H).
$$
事实上在第 $j$ 层，子胞尺度为 $d\asymp l L^{-j}$，因子 $(r/d)^{15}$ 可写成 $(r/l)^{15}(l/d)^{15}$。应用全区间比较给的某一 $\rho_*<3$，$m_d\lesssim(d/l)^{3-\rho_*}m_l$，选 $p(3-\rho_*)>15$ 再选 $L$，其余求和相同。底层原界 $C(m_r H+n A)$ 亦由 $m_r/m_l\le(r/l)^3$ 和 $m_l\gtrsim l^{3-\rho_*}$ 吸收。最后每个 $a$ 恰在一胞中，故用零次矩插值即有 (7)，只需 $15/p<\xi$。

在 (6) 按 $V$ 求和，除以 $2m_r$，用 (7) 得
$$
   \frac1{2m_r}\sum_{R_x\le K} a_x
       \lesssim K\frac{q_l}{q_r}(r/l)^\xi
                                   A^{1-1/p}(A+H)^{1/p}.
$$
任给 $\xi>0$ 有 $q_l/q_r\lesssim_\xi (r/l)^\xi$。在 $R_x>K$ 部分直接用[按单弱端分层](level.md#按一枚弱端的读数分层)，贡献至多
$C K^{-\theta} B^{1-1/p}(A+H)^{1/p}$。$H>A$ 时约去 $H^{1/p}$ 并升幂；$H\le A$ 时原结论直接成立。先取 $\xi$ 小再取 $p$ 大，使 $(1+2\xi)p/(p-1)\le 1+\epsilon$，证明 (1)。

## 只用格点量的换端

按[共同首段 (3)](stop.md#首段的公共测度)将 (1) 积分，不必再验前缀后的磁窗亏损。由此对所有充分大的 $R$，$1\le K\le cR$ 及任一 $0\le F\le1$ 有
$$
 \boxed{\qquad
      \mathcal H(F)\lesssim_{\theta,\epsilon}
             K^{1+\epsilon}\mathcal A(F)+K^{-\theta}\mathcal B(F).
       \qquad}                                                     \tag{8}
$$
这一步不含格距余项，亦不要求首段事件的概率有任何下界。
