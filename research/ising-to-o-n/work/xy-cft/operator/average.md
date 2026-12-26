# 单环的正场只付总量

**条件原格定理，研究推导待复核。** 三维最近邻临界自由 XY，假设[标准柱曲率界 H](../../os/vector/twist.md)。取[单环比较](pivot.md)的 $I,B,A_r,F_r(w),T_r(w)$ 和[齐次横向质量](mass.md)的 $m_T$。$w\ge0$ 支在 $A_r=Q_{6r}\setminus Q_{2r}$，允许任意集中。本页把[平均剂量](../aperture/average.md)中的高于一次的矩降到一次。关键是先加一份共同的纵场，在这份背景上平均每个平移场对指定曲率的损失。

## 结论

存在常数 $c_0,C_0,\epsilon_0>0$，使任意一个充分大整数 $r$、任意 $b>0$ 满足
$$
  \boxed{\quad
         r^{-3}\sum_i w_i\le b,\qquad
         F_r(w)\le\epsilon_0
          \quad\Longrightarrow\quad
         r m_T(C_0 b)\ge c_0 .
         \quad}                                                    \tag{1}
$$
前提也可改为 $T_r(w)\le\epsilon_0'$。在同一常数下，任意充分大 $R$ 有
$$
                F_R(C_0 b\mathbf1_{A_R})\le C e^{-cR/r} .          \tag{2}
$$
不要求 $r$ 以下有其它好尺度。若再有[非零磁场全格距极限 W](../normalization.md)，令 $a_r^2=G_\infty(0,re_1)$，$H_r=1/(r^3a_r)$。则
$$
        F_r(w)\le\epsilon_0
                \quad\Longrightarrow\quad
        1+a_r\sum_i w_i\ge c/[r m_T(H_r)] .                         \tag{3}
$$
因此在[普通桥纪录下的整段](../aperture/mass.md#结论)上，若 $r m_T(H_r)\le M^{-\delta}$，则所有 $a_r\sum_iw_i\le c' M^\delta$ 的表都有 $F_r(w)>\epsilon_0$，$c'$ 固定充分小且 $M$ 充分大。反过来，在 W、H 下，若对一切大 $r$ 都能用总量 $C/a_r$ 通过这一次固定门槛，则有全尺度 U。

## 把所有平移放在同一图上

取自由图 $Q_{9r}$，两组硬端及中间区域取为
$$
            I'=Q_{\lfloor r/2\rfloor},\qquad
            B'=\partial Q_{9r},\qquad
            D=Q_{7r}\setminus Q_{\lfloor3r/2\rfloor}.
$$
记其混合对数密度及直接曲率为 $F'(z),T'(z)$，$z\ge0$ 支在 $D$。对 $a\in Q_{\lfloor r/8\rfloor}$ 置 $w^a_i=w_{i-a}$，则
$$
          \operatorname{supp}w^a\subset D,\qquad
          F'(w^a)\le F_r(w),\qquad
          T'(w^a)\le C\sqrt{F_r(w)} .                              \tag{4}
$$
事实上，将内端从 $I'$ 扩大至 $a+Q_r$，将外端 $B'$ 扩大为 $B'\cup(a+B)$。混合对数密度只增，这由两端分别增场的 Ginibre 比较及硬极限得到。给定 $a+B$ 全正后，内端与 $B'$ 被分隔，故此时可去掉外端中的 $B'$，混合对数密度不变。现在按[补内洞和补外图 (4)](../winding/replace.md#环内换一次)回到原自由环的上界。具体地，补内洞时外端在内端全正下的密度不变，外端原密度只增。补外图时改用内端在外端全正下的密度除以内端原密度。这个论证只比较对数密度，不用指定两组曲率在改变图时的单调性。

最后一项用[单环比较 (1)](pivot.md#结论)。其证明只需在两组硬端传入的场及 $z$ 之间有固定比例的间隔，所以上述半径也可使用。特别 $D$ 的内外沿分别与两个硬端相隔至少 $r$。

## 在共同背景上计算一次

先对任意非负背景 $z$ 和任意增量 $d\ge0$ 计算，二者都支在 $D$。钉住两硬端以后删去端点，将穿过端界的边记成内、外两组场 $u,v$。则 $T'(z)=u^{\mathsf T}K_{u+v+z}v$，$K$ 是剩余图上沿纵向加场后的横向二点。有
$$
 \boxed{\qquad
      0\le T'(z)-T'(z+d)\le u^{\mathsf T} K_{u+z} d .
       \qquad}                                                     \tag{5}
$$
这正是[平均剂量 (7)](../aperture/average.md#丢掉大剂量尾部)的计算在撤去共同背景以前的形式。令 $h=u+v+z$。按[横向核逐项单调](../../lee/response.md#正场与分离源)及[两组角速度 (3)–(4)](../../lee/phase/rayleigh.md#标签相位与重定向)，
$$
 \begin{aligned}
   u^{\mathsf T}(K_h-K_{h+d})v
    &\le u^{\mathsf T}(K_h-K_{h+d})(v+z)\\
    &\le u^{\mathsf T}K_{h+d}d
     \le u^{\mathsf T}K_{u+z}d .
 \end{aligned}
$$
中行只是将 $v+z$ 合为一组，再把 $d$ 加到同一组。因为 $u,z$ 有固定比例间隔，另有
$$
                         u^{\mathsf T}K_{u+z}z\le C                 \tag{6}
$$
由两标签曲率单调性、[固定比例分片](../../lee/series.md#串联与分片)和 H 得到。

现在固定 $z=C_0 b\mathbf1_D$。在平移盒上均匀取 $a$，每点均有
$$
      E_a w^a_i\le
             |Q_{\lfloor r/8\rfloor}|^{-1}\Big(\sum_j w_j\Big)
                          \mathbf1_D(i)\le(C/C_0)z_i .
$$
对每一份 $w^a$ 先在同一 $z$ 处用 (5)。再用 $T'(z+w^a)\le T'(w^a)$ 及 (4)、(6)，得
$$
      \boxed{\quad
        T'(C_0 b\mathbf1_D)
                \le C\sqrt{F_r(w)} + C/C_0 .
           \quad}                                                  \tag{7}
$$
这里没有要求不同平移的场在同一个位置同时小。对新增场付费的核只看原来共同的一份 $z$，这是能只用一次矩的原因。

## 回到质量

取 (7) 右端小于一个充分小的固定常数，先定 $C_0$，再定 $\epsilon_0$。由[两枚横号的比较和穿越链](pivot.md#由单环传到全格)即得 (1)。确切地，用 $I',B'$ 各自全锁至一个横向号的几何，给定 $Q_{9r}$ 外的横振幅与外外开闭后，齐次 $C_0 b$ 场下的内部穿越率至多 $C T'(z)$。按步长 $\lfloor r/2\rfloor$ 分最近中心格块，固定长的链有至多指数多种选择，每条简单链能按固定多种颜色选取正比例的互不相邻九倍 $r$ 盒。选定小常数时只须支付这一固定几何。若使用 $T_r(w)$ 作前提，先用 $F_r(w)\le2\log(2)\,T_r(w)$。

再由[质量给自由环压强 (1)](mass.md#结论)有 (2)。取 $b=H_r+r^{-3}\sum_i w_i$，令 $C_0\ge1$。由[右半平面割线 (1)](../../lee/slit.md)
$$
                   m_T(H_r)\ge
                \frac{2}{\pi}\frac{H_r}{C_0 b}\,m_T(C_0 b)
$$
得到 (3)。最后一项关于 U 的推论用[自然质量与固定剂量等价 (2)](mass.md#结论)。尚未证明有可通过门槛而总量满足这一级别的场。
