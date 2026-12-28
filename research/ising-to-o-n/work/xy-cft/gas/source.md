# 正向真空坐标的大小由单个活动的三次系数决定

**原格研究推导，待复核。** 用 [Ga7](filter.md) 的字母层、半宽 $R\asymp d^{-\alpha}$、两段空白及真壁读法，$\gamma=\rho/2\ge1$。在 [Z86](../sixshell/cubic.md#结论) 令 $Z=|z_0|$ 并写
$$
                   f\in P_{\rm x}V_3,\qquad a=|f|.
$$
下标 $\rm x$ 指非磁全带。$\kappa$ 表该文的正幂余量。本页的 $a$ 与速度无关。仍用 $P$ 记原格全格联合律。各壁行作用在内部读数上时，先将内部读数给真角壁作全格条件预测。

## 结论

在[反例窗口](../activation/velocity.md#先选反例列)内，给定三次正底轨道 $O$。可以选定 [Z88](../sixshell/apex.md#同一份反演对称几何) 的同一几何，对 $t=t(R)$ 的[整段实际坐标](../extended/ray.md#两个实际坐标)有
$$
           \boxed{\quad |r_O^+(t)|\le C a+C d^{\gamma+c}.\quad}     \tag{1}
$$
$c>0$ 固定。若 $a\ge d^{\gamma+c/2}$、$f/a\to v$，则
$$
                 \limsup |r_O^+(t)|/a\le C |P_O v| ,              \tag{2}
$$
$P_O$ 是本轨道正底层的投影。按 [C111 的地方试验](../closure/calibrate.md#内侧只留一枚) 选用局部项时，还有
$$
                 \liminf r_O^+(t)/a\ge c_O |P_O v| .               \tag{3}
$$
可对全部三次轨道同时选取。先给 $H>10(\gamma+10)$ 和相应 Ga5 精度，再取 $\alpha$，随后取
$$
     0<y<\min(\alpha/20,\kappa/1000),\qquad c=\kappa/4
$$
以及所需的小 $\omega,\xi$。各轨道可选自己的 $K$。固定 [Ac5](../activation/forward.md#改进同一个正转移) 的 $\epsilon\le1/100$、$A>20$ 并容许按 [Z90](../sixshell/reflect.md#结论) 另增 $A$ 或缩小 $\epsilon$。两段空白确定后，按 Ga7 把真空期望取得足够小，再加充分小的正常数。允许局部项与环带的全部固定精度先于窗口选定。

## 在每枚活动的外侧停下

令 $J=\lceil 3yL/\log K\rceil,\ U_i=\prod_{0\le l<i}F_l$。取 Z88 的[同一末端归一行 (1)](../sixshell/apex.md#将整条归一行前移) $\Lambda_j$，在 $R_j$ 壁读取。以原坐标的实际末端作公共末端，令
$$
       b_0=1,\qquad b_j=K^{3j}/\prod_{l<j}\sigma_{t(R_l)} .
$$
则 $b_j\le K^{4j}$，对任一 $j\le J$ 有
$$
           r_O^+(t)=b_j\Lambda_j(U_j),\qquad
     \|\Lambda_j\|_*\le C,\quad P|\Lambda_j|\le C d^{\gamma-\epsilon}.
                                                                    \tag{4}
$$
负部的对偶范数至多 $d^{3H}$。以下在各个有界非负读数上作不等式时，这一误差即使求和也可计入 $d^{H/2}$。特别逐值有
$$
                 1\le V_D+\sum_{w\in B_D} Z_w ,
               \qquad Z_w=|z_w|,\quad D=\lfloor d^{-\alpha-2y}\rfloor .
$$
确实将各个大于一的因子先换成一，直接用有限积的不等式。用在 (4) 的 $j=J$。乘 $V_D$ 的一项舍掉 $n$ 以后的环带，按 [Ga7 (1)](filter.md#结论) 在 $D d^{-\omega}$ 壁的费用至多 $C d^H$，传到 $R_J$ 只再付共同常数。这里 $R_J/(D d^{-\omega})\to\infty$，前置 $b_J$ 也可吸收。

每个 $w$ 取最小的 $j\ge0$ 使 $|w|_\infty\le R_j/100$，集合记 $I_j$。由于活动支撑半宽至多 $d^{-\xi}=o(R)$，它在 $R_j$ 以内。后面的 $F_j,\ldots,F_{J-1}$ 逐项保留，按归一行的递推有
$$
             b_J\Lambda_J(U_J Z_w)=b_j\Lambda_j(U_j Z_w).
$$
以下令 $i=(j-4)_+$。舍掉下端最后至多四份乘子，得
$$
  r_O^+(t)\le C d^{H/2}+
            \sum_{j=0}^J b_j\sum_{w\in I_j}\Lambda_j(U_i Z_w).
                                                                    \tag{5}
$$

## 保留前段使位置求和收敛

$i>0$ 时 $|w|_\infty>R_{j-1}/100=K^3R_i/100$。取 $K$ 足够大，$w$ 上的 $R/1000$ 小壁和 $R_i$ 可以在 $R_j$ 的四倍自由盒中同时切出。$i=0$ 时只用前一壁。将 [Z86 (1)–(2)](../sixshell/cubic.md#结论) 的 $Y_{1/1000}$、$W_3(t) f$ 各自平移到 $w$，后者记 $W^w(f)$。真格原点取一格胞中心，$w$ 表相同格胞的位移。磁项有上确界 $d^{1/10}$，用 $|U_i|\le1$ 和 (4) 的真一阶支付。余项按小壁支付。因此
$$
   \left|\Lambda_j(U_i Z_w)-R^{-3}\Lambda_j(U_i W^w(f))\right|
           \le C d^{1/10+\gamma-\epsilon}+C R^{-3}d^{\gamma+\kappa}.
                                                                    \tag{6}
$$
两项费用各乘至多 $C R^3 K^{7J}$，总和仍为 $O(d^{\gamma+2c})$。同样切盒，利用 [Ac5 (2)](../activation/forward.md#改进同一个正转移) 在每一步不带 $K^3$ 归一时的递推，得到
$$
 \begin{split}
   |\Lambda_j(U_i W^w(f))|
        &\le C a\,m_{R_i}(U_i)\\
        &\le C a\left(K^{-(A+3)i}+d^{\gamma-\epsilon}\right).
 \end{split}                                                        \tag{7}
$$
确实 $U_i$ 的预测在各壁的上确界不超过一。$W^w(f)$ 在自己的小壁有界于 $C a$，常数可依赖固定小壁比例。由于 $|I_j|\le C R^3 K^{3j}$，代入 (5) 的费用至多
$$
             C a\sum_{j=0}^J K^{7j}
                     \left(K^{-(A+3)(j-4)_+}+d^{\gamma-\epsilon}\right)
                 \le C'a .
$$
结合 $r_O^+(t)$ 的指数负部即得 (1)。上式除去 $a$ 后，$j\ge M$ 的费用上极限随 $M\to\infty$ 趋零。

## 辨认荷

若 $a\ge d^{\gamma+c/2}$，则由 [Z87](../sixshell/activity.md) 知 $v$ 只含允许的三次正底，分量非负且同轨道相等。对每个固定 $j$ 有
$$
        \sup_{w\in I_j}
          |\Lambda_j(U_i W^w((1-P_O)v))|\longrightarrow0.           \tag{8}
$$
取最坏位置的收敛子列，以 $R$ 作单位。先按[归一行的几何尾 (5)](../extended/ray.md#一维主项的两向乘积)把末端截为任意固定步数。残差对全部这些位置一致，因为 (7) 的第一行也给整个列的真壁上盖。截下的分母有固定正下界。有限行在基点只配本轨道，确实其有限外测在对应荷内，Gram 逆按荷分块。每个乘子的小壁均可在外面恢复成磁点多项式，固定几何下乘法保荷。位移后仍在原荷，且位置与保留环带严格相隔，故每份固定截断的极限为零。最后放长截断即得 (8)。

将 (5) 除以 $a$，先看 $j<M$ 用 (8) 去掉轨道外的部分，用 (7) 求和时只剩 $|P_Ov|$。再让 $M\to\infty$ 处理其余项即得 (2)。

## 内盒给出下界

在 $I_0$ 中再取 $|w|_\infty\le bR$，其中 $0<b<1/100$ 固定足够小，记集合为 $I$。用 [C111 的双位置估计](../closure/calibrate.md#内侧只留一枚)，在本壁有
$$
          m_R\left(\left(\sum_{w\in I} Z_w-2\right)_+\right)
                                             \le C R^6 d^{3\rho/4}.
                                                                    \tag{9}
$$
说明计数。$Z_w\le d^{1/10}$ 的全体和逐值为 $o(1)$，每个 $Z_w\le1$。其余每个位置对应不同分量，各给出分量内一处只读对数幂半宽的见证，单点概率至多 $d^{3\rho/4}$，异分量的见证相距大于 $d^{-\xi/2}$。若有 $k\ge2$ 个，正部至多 $2\binom{k}{2}$。取见证对求和，以两只小壁分别用二阶起步和共同切盒，即得 (9)。右侧是 $o(a)$。

用 $\Lambda_0$ 读 (9) 的逐值不等式，负部及 (6) 的总误差仍为 $o(a)$。于是
$$
     2 r_O^+(t)/a\ \ge\
                R^{-3}\sum_{w\in I}\Lambda_0(W^w(P_Ov))+o(1).
$$
用到了 (8) 及 $f/a\to v$。$P_Ov$ 等于轨道单位和 $e_O$ 乘 $|P_Ov|$。原点恰有 $\Lambda_0 W^0(e_O)=1$，而
$$
       \lim_{b\downarrow0}\limsup
          \sup_{|w|_\infty\le bR}m_R(W^w(e_O)-W^0(e_O))=0
$$
由[同点态的壁比较](../extended/alphabet.md#一枚点的读法)或[正距内的位移](../pulse/cube.md#任意严格内点的混合式)即得。取 $b$ 使每项相对系数至少 $1/2$，格胞计数除以 $R^3$ 趋于 $8b^3$，给出 (3)。

所以在所选几何下，[反向真空坐标](../sixshell/reflect.md)也有 (1) 型上盖，只须把 $c$ 再缩小。分量选择的 (2) 同样传到反向，但 (3) 的这一步用正向插入，未给反向下界。
