# 发散压强迫使正场下的小片远臂

**原格定理，研究推导待复核。** 取[正场反射缝](field.md)的周期盒、$n,A_n,Q_n,M(h)$。设 $A_n\to\infty$ 沿某无界列成立，令
$$
      Q_n(h)=A_n/2,\qquad \ell=(h M(h))^{-1/3}=n(2/A_n)^{1/3}.
$$
在 $\beta_\chi$ 已知 $A_n\lesssim n^\gamma$，$0<\gamma<1$，见[同尺度曲率界](trace.md#只要求一只柱)及[柱曲率幂](../intersect/stiff.md)。因而 $h\to0$ 且 $\ell\to\infty$。下面的判据不要求全格距磁极限。

## 两个同时事件

三只周期盒各自的实际磁化记为 $m_i(h)$，场沿 $X$。三只同时满足
$$
 \boxed{\quad
       m_i(h)\asymp M(h),\qquad
       E_{\Lambda_i,h}\left|
         \frac1{|U|}\sum_{x\in U}s_x-m_i(h)e_1\right|^2
                   \le C m_i(h)^2\ell^3/|U|
          \quad(\varnothing\ne U\subset\Lambda_i).
       \quad}                                                        \tag{1}
$$
另一方面，存在其中一只 $\Lambda_i$，在所选场下，对任意固定投影轴作 Wolff 簇抽样。取垂直于第 $i$ 步加倍方向、任意位置的正方形格点片 $B_s$，边长 $1\le s\le n/4$。取过该片的整张坐标面及其对侧面 $F$，相距 $\lfloor n/2\rfloor$。则
$$
 \boxed{\quad
   \Pr_{\Lambda_i,h}\{B_s\not\longleftrightarrow F\}
       \le \exp[-c A_n(s/n)^2].
       \quad}                                                        \tag{2}
$$
可在同一只周期盒上对每个位置、尺度和投影轴使用这个概率界。开边只在物理边上取，不将场腿用于连接。特别 $s=\lfloor\ell\rfloor$ 时指数的绝对值至少为 $c' A_n^{1/3}$。当 $s=\lfloor n A_n^{-\alpha}\rfloor$、$1/3<\alpha<1/2$ 时，$\Pr(B_s\leftrightarrow F)\to1$，而任意边长 $s$ 的立方盒内满足 $h m_i(h)s^3\to0$。

所以若沿给定的 $n$ 列，能在所有 $h\downarrow0$、$Q_n(h)\to\infty$ 且 $m_i(h)\asymp M(h)$ 的这三种几何上，对自然片 $s=\lfloor(hM(h))^{-1/3}\rfloor$ 和横向投影证
$$
     -\log\Pr_{\Lambda_i,h}\{B_s\not\longleftrightarrow F\}
                              =o(Q_n(h)^{1/3}),
$$
则该列 $A_n$ 有界。[单一压强读数](scale.md)随即给出圆盘势的共终上界。这里甚至可以只考察 $Q_n(h)=A_n/2$ 和 $Q_n(h)\to\infty$。小片估计仍缺，不能从 (1) 单独得到。

## 磁化的双边估计

写 $p_{\Lambda_i}(u)$ 表每点压强，$u\ge0$。由[正场反射缝 (1)](field.md)及逐轴单调，
$$
          0\le p_{\Lambda_i}(u)-p(u)\le16 A_n/n^3.
$$
正场的 [Ward 求和和纵横比较](../../lee/partner.md#两次独立配对)给 $0\le m_i'(u)\le m_i(u)/u$，全格亦有 $M(2u)\le2M(u)$。所以
$$
 \begin{aligned}
 m_i(h)
 &\le [p_{\Lambda_i}(2h)-p_{\Lambda_i}(h)]/h
        \le 2M(h)+16 A_n/(n^3 h),\\
 m_i(Kh)
 &\ge [p_{\Lambda_i}(Kh)-p_{\Lambda_i}(h)]/[(K-1)h]
        \ge M(h)-16 A_n/[n^3(K-1)h].
 \end{aligned}
$$
取 $K=65$，用 $m_i(Kh)\le K m_i(h)$ 得所需双边。对于任意 $U$，横向方差至多为 $m_i(h)|U|/h$，纵向方差亦然。代入即得 (1)。

## 只覆盖一个平面

由[反射缝 (1)](field.md)至少一个 $r_i(h)\ge A_n/28$，固定这一只盒。先取 $Y$ 投影。振幅条件下的 FK 开边有正关联，递增事件的条件概率随 $|Y|$ 逐点不减，振幅本身也有正关联，故开边的退火律有正关联。平移接缝不改变闭路的奇偶检验。把任意一张垂直于加倍方向的面用至多 $C(n/s)^2$ 张相同的小片盖住。若每片都连不到 $F$，则全部开放闭路在该方向的绕数均为零。由 FKG 及平移不变性，
$$
 \Pr_{\Lambda_i,h}\{B_s\not\longleftrightarrow F\}^{C(n/s)^2}
          \ \le R_i(h)\le e^{-A_n/28}.
$$
得到 (2)。更一般地，将每个小片上的点都要求不属于任何有非零该向绕数的分量，也得到相同的失败概率上界，只须在上一式换用对应的递减事件。

最后对任意投影，改用该投影为第二轴。两轴各取符号使外场分量为 $u,v\ge0$，$u^2+v^2=h^2$。从 $(h,0)$ 先将第一轴场降至 $u$，再将第二轴场升至 $v$。给定两轴绝对值，第二轴的物理 FK 边随自己的场增加而随机增加，这是在 Ising 图中接一枚场点、增大源边再只保留普通边的 FKG 比较。给定 $|Y|$ 时，第一步不动第二轴边的条件律。$|Y|$ 的边缘在两步中都随机增大，因为增大第二轴场的对数密度导数对 $|Y|$ 递增，增大第一轴场的则递减，且两场版本仍有[振幅格条件](field.md#允许带非负场的双盖)。所以全部投影的递增开边事件均由原横向给出下界。这一比较只对各自的概率成立，不假设不同投影的边可以同时单调耦合。
