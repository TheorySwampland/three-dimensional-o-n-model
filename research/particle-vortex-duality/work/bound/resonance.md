# 两个不共度的优选圆环与高尾的密集切换

**条件定理，研究推导待复核。** 采用[空间闭线的远尾](filament.md)的先格距后长度极限、标准柱上界及 $0<\mu<\infty$。在三维取 $p$ 条互离的有向光滑嵌入闭线 $\gamma_i$，各自对某一线性高度有恰好两个非退化临界点。允许各自选取不同高度。选择实光滑紧支一形式 $F$，使
$$
  F(\gamma_i(s))=a\,\dot\gamma_i(s)^\flat,\qquad
  a-|F(x)|\ge c\min\{1,\operatorname{dist}(x,\cup_i\gamma_i)^2\}.
$$
参数均为弧长，$a>0$ 在各线相同。例如在互离法管中分别取[长度标定 (1)](normal.md)的构造，管外取零。写
$$
     \alpha=\mu/a,\qquad q=Q(F),\qquad z=x-\alpha q,\qquad
     v_i=a\,\operatorname{length}(\gamma_i),\qquad
     S=\Big\{\sum_i j_i v_i:j_i\in\mathbb Z_{\ge0}\Big\}.
$$
令 $R_F$ 为 $Y_L(F)>x$ 的速度 $L$ 尾率。对充分大 $z$，它存在并有
$$
 \boxed{\qquad
 R_F(x)-\alpha x+\tfrac12\alpha^2 q
              \ \asymp_F\ \frac{\operatorname{dist}(z,S)^2}{z}.
        \qquad}                                                       \tag{1}
$$
在 $S$ 的每两个相邻充分大值之间至少有一处**严格向下的导数跳跃**。该结论不把 $\gamma_i$ 约定成处在同一平面，也不要求磁质量可见。

一个具体例子是 $p=2$，取两条相距正距的圆，半径比为黄金比 $(1+\sqrt5)/2$。则每个 $T$ 充分大时，
$$
  \boxed{\qquad
      \sup_{T\le z\le2T}\big(R_F(x)-\alpha x+\tfrac12\alpha^2 q\big)
                          \asymp_F T^{-3} .
        \qquad}                                                       \tag{2}
$$
在这个区间内至少有 $c_F T^2$ 处不可微点。相反两圆的半径比为有理数时，(2) 中的阶为 $T^{-1}$。这两种量级比较的是先取长度阶概率极限之后的标量函数。

## 非负绕行向量

在每条管中取[驻线族](normal.md#法管中的驻线)，记 $\gamma_{i,\lambda}$、$H_i(\lambda)$ 及 $v_i(\lambda)=-H_i'(\lambda)$。各 $H_i(\alpha)=0$，$v_i(\alpha)=v_i>0$，$v_i'$ 在共同的小区间严格正。逐管使用带切口的 $\psi_{i,\lambda}$。由于管互离，[式 (5)](normal.md#逐向量的闭一形式) 的逐向量标定可以在第 $i$ 管用参数 $\lambda_i$，在其他管取 $\alpha$，管外保留严格余量。为免混淆，$\lambda_i F$ 只用于第 $i$ 管内部整条的闭路，不给途经几管的闭路作分段换参。

具体地取 $N\in\mathcal I$，用保总变差的闭线分解。若
$$
                    D(N)=\mu\|N\|_{\rm TV}-\alpha N(F)
$$
足够小，每条闭线要么完全在某一管内，要么全在全部小管之外。后一批按[法管外的严格估计 (6)](normal.md#逐向量的闭一形式)收费。前一批每管的单独缺额非负，总和至多 $D(N)$，故其总整数绕行 $j_i$ 都非负。确实若某管 $j_i<0$，以其单独的 $V_i=N_i(F)$ 读数，先由 $V_i\ge-D(N)/(2\alpha)$，再在标定中取固定 $\lambda_i>\alpha$，得到
$$
       D(N)\ge(\lambda_i-\alpha)V_i+j_iH_i(\lambda_i)
                       \ge-O(D(N))+|H_i(\lambda_i)|,
$$
矛盾。于是对共同参数 $\lambda$，有
$$
      \mu\|N\|_{\rm TV}-\lambda N(F)\ge\sum_i j_iH_i(\lambda),
       \qquad \sum_i j_i\le C\|N\|_{\rm TV}.
$$
等号要求 $N=\sum_i j_i[\gamma_{i,\lambda}]$。

## 取最小包络

记 $s_j=\sum_i j_i v_i$，$j$ 是非负整数向量。由[单管式 (4)–(6)](filament.md#从标定选出整数)，只用第一管的候选已给出相对于 $\alpha x-\alpha^2q/2$ 的额外费用 $O(1/z)$。因此任何可竞争的 $N$ 必有 $D(N)=O(1/z)$，$V=N(F)=z+O(1)$，$\|N\|_{\rm TV}=O(z)$。取共同参数 $\lambda=\alpha\pm1/z$，按上节同一整数向量的标定有
$$
              D(N)\ge(\lambda-\alpha)(V-s_j)-O(1/z),
$$
所以 $|s_j-z|\le C_0$。对这一固定误差内的每个 $j$，方程
$$
                q\lambda_j+\sum_i j_i v_i(\lambda_j)=x
$$
有唯一邻近 $\alpha$ 的解。按平方费用的对偶，$j$ 的额外费用恰为
$$
 P_j(z)=\sum_i j_i H_i(\lambda_j)
          +(\lambda_j-\alpha)x-q(\lambda_j^2-\alpha^2)/2 .
$$
由上节的等号条件和[闭流与平方合并](bridge.md#星形投影及相加)，这份候选确有开集下盖，故
$$
              R_F(x)=\alpha x-\alpha^2 q/2+\min_j P_j(z).
$$
各最优候选的条件集中结论见[单管的同一论证](filament.md#切换及实际下盖)。若 $z=s_j$，最优者只能取满足该等式的向量，且 $\lambda_j=\alpha$。当 $v_i$ 在有理数上独立时，此时只有一份三维极小者。

每个有竞争力的 $j$ 都满足 $|j|_1\asymp z$。$P_j$ 在 $s_j$ 处值及一阶导为零，且
$$
                P_j'(z)=\lambda_j-\alpha,\qquad
       P_j''(z)=\frac{1}{q+\sum_i j_i v_i'(\lambda_j)}
                                            \asymp z^{-1}.
$$
这个估计在 $|s_j-z|\le C$ 的任意固定范围一致。取最小并给一个最近的 $s_j$，得到 (1)，即使两者差任意小仍成立。在 $S$ 的任意两个相邻大值之间，只需一批有限分支，可将 $C$ 增至覆盖整个闭区间及所有可能候选，因为间隔至多 $v_1$。额外费用的包络在两端为零，内部严格正，故有内部极大点。该点没有一条分支的导数为零，因为区间中没有 $s_j$。包络左导是并列最优者导数的最大值，右导是最小值。于是左导严格正，右导严格负，证明切换。

## 两个圆的间距

半径比有理时，$S$ 落在一维格上，间距有正下界，且含 $v_1$ 的全部非负整数倍，故直接用 (1)。比值无理时，$S\cap[T,2T]$ 的个数在 $c T^2$ 与 $C T^2$ 之间。上界按两整数的范围，下界可取各 $j_i v_i$ 在 $[0.6T,0.9T]$ 的全部组合，且没有重数。故有上述数量的切换和至少一处距 $S$ 不小于 $c/T$，给出 (2) 的下界。

黄金比情形除以 $v_1$，记 $v_2/v_1=\phi=(1+\sqrt5)/2$。取相邻 Fibonacci 数 $r,p$，令 $r$ 为不超过 $T/(4v_2)$ 的最大一项，则 $r\asymp T$。递推给 $\gcd(r,p)=1$ 且 $|\phi-p/r|\le C/r^2$，后一式由 $F_{m+1}-\phi F_m=(-1/\phi)^m$ 及递推直接得到。$0\le j_2<r$ 时，$j_2 p/r$ 的小数部分恰遍历网宽 $1/r$ 的格点，故 $j_2\phi$ 模一至多有 $C'/T$ 的覆盖误差。补上适当整数 $j_1$ 逼近 $z/v_1$，它为非负，因 $j_2v_2\le T/4$。故整段的最大间隙至多 $C''/T$，(1) 给出 (2)。
