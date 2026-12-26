# 一张有限自由盒的三项检验保住单磁层原子

**研究定理，推导待复核。** 三维最近邻零场自由 XY，$b_R<\beta_\chi$，$m=m_{\rm ax}(b_R)$，$0<c_0\le Rm\le C_0$。可用[原格反演](inversion.md)取 $Rm=\mu$。用临界盒平均点积 $v_R^2=X_R/R^3$ 作磁单位。下文给出**不用柱曲率**的一个充分条件。它只测一个固定时间隔开的两片角密度、片与一点的混合项及普通磁二点。尚未验证原格满足这项严格不等式。

## 三项

$D=\{0\}\times\{0,\ldots,R-1\}^2$，时间取第一轴，$n=2K R$，$K\ge10$ 固定整数。用 $D'=D+(n,z)$，$x=(n,z)$。写 $p_D(0)$ 为 $D$ 内全部角在零处的联合密度，以乘积概率 Haar 为参照。类似地 $p_{D,D'}(\alpha,\gamma)$ 在两片上分别取同一角 $\alpha,\gamma$。定义
$$
 \begin{aligned}
   c(z)&=\int\cos(\alpha-\gamma)
           \frac{p_{D,D'}(\alpha,\gamma)}{p_D(0)p_{D'}(0)}
                                      \frac{d\alpha\,d\gamma}{(2\pi)^2},\\
   d(z)&=\frac{1}{v_R}\mathbb E[X_x\mid\theta_D=0],\qquad
   g(z)=\frac{1}{v_R^2}\mathbb E[s_0\cdot s_x],\qquad
                  X_x=\cos\theta_x .
 \end{aligned}
$$
以上各项可在同一只有限自由盒计算。取 $L=\lceil B R\log R\rceil$，$B$ 只需依赖 $c_0$ 充分大，在 $Q_{4L}$ 自由盒读这三项，记下标 $L$。给定实数 $|u_R|\le C$，计算
$$
         \mathcal D_R=
            \frac{e^{mn}}{R^2}\sum_{|z|_\infty\le L}
                 [c_L(z)-2u_R d_L(z)+u_R^2 g_L(z)] .
$$
若有一列这样的 $u_R$ 使
$$
                          \boxed{\quad \limsup_R\mathcal D_R<1,\quad} \tag{1}
$$
则在同一列有
$$
             \boxed{\quad a(b_R)\asymp R^2 v_R^2,\qquad
                               \chi(b_R)\asymp X_R .\quad}           \tag{2}
$$
也可把 $\mathcal D_R$ 换成在任意固定有界闭区间上取最小值。沿 $Rm\to\mu$ 时，[真实层谱 (4)](limit.md#一个二阶矩与一个层谱检验)有 $\sigma(\{\mu\})>0$，分离磁窗非零，磁可见质量等于 $\mu$。这一点无需先排除临界二点的接触质量。

## 全格的阈值一

先用全格三项并对全部 $z$ 求和，记所得为 $\mathcal D_R^\infty$。用
$$
   Z=e^{i\theta},\qquad
   V=\int e^{i\alpha}\frac{p_{D\mid Y}(\alpha)}{p_D(0)}
                       \frac{d\alpha}{2\pi},\qquad Y=s_{\partial Q_{5R}} .
$$
每个固定格距上 $V$ 是有界局部函数，不要求上界一致。若两份 $V$ 相距时间 $n$，两组内盒由壳分隔，故 $\mathbb E[\bar V\tau_{(n,z)}V]=c(z)$，相应混合对为 $v_R d(z)$。角共轭使读数实。定义时间 $k=n/2$ 的反射 $\vartheta_k$，令
$$
          [F,G]_k=\sum_z\mathbb E[\bar F\,\tau_{(0,z)}\vartheta_k G].
$$
两槽支在 $t\le k$。在本文所用的荷一局部函数上各和绝对收敛，反射正性见[平面和的反射内积](fixed.md#一个固定向量同时控制所有时间)。$V,Z_0$ 均关于时间零镜像不变。故
$$
               [V-u_R Z_0/v_R,V-u_R Z_0/v_R]_k
                                 =R^2 e^{-mn}\mathcal D_R^\infty .
$$
两项混合之和在横向求和后相同，毋须片中心取在原点。

令 $H_l$ 为当温整层点积和。对任一 $l>k$，有
$$
       R\sqrt{H_{2l}}
        \le A_l=\sum_z\mathbb E[\bar V Z_{(l,z)}]
        \le |u_R| H_l/v_R+
           R e^{-km}\sqrt{\mathcal D_R^\infty}\sqrt{H_{2l-2k}} .   \tag{3}
$$
首式在[整面条件平均 (4)](patch.md#把平面命中读成一个强极限)上使用[复一荷的外角上界 (3)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)。每一项条件均值的模不超过全对齐时的第一色均值，因而无需 $\sqrt2$。末式只是在 $[\ ,\ ]_k$ 上用 Cauchy，另一端用 $Z_{(2k-l,0)}$。由[原格层原子](inversion.md#整层谱的原子) $a>0$，在 (3) 乘 $e^{ml}$ 后令 $l\to\infty$，得
$$
             \boxed{\qquad 1\le
                      |u_R|\frac{\sqrt a}{R v_R}
                                    +\sqrt{\mathcal D_R^\infty} .\qquad} \tag{4}
$$
因此只要 (1) 对全格成立，第一项一致离零。再由 $a\coth(m/2)\le\chi\lesssim X_R$ 即得 (2)。

## 为何有限盒足够

一切常数均可依赖 $K,c_0,C_0$ 和系数上界。首先，当两组 $A,A'$ 各是上述一片或一个点且相隔 $d\gg R$ 时，在全格或有限自由图都有
$$
              T(A,A')\le C R^4 e^{-md}.
$$
逐端[分片至单点](../../../ising-to-o-n/work/lee/series.md#串联与分片)，再用单点的 $\tau=G_b\le e^{-md}$ 以及 $T\le2\tau/(1-\tau)$ 即得。全对齐的联合密度除以两份单独密度，至多为 $\exp(2\log(2)T)$，见[钉扎密度 (3)](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md#局部钉扎密度)，此项本身不假定柱界。把两份角各自平均，所得比值 $U$ 至少一，由星形边增权的 Ginibre 正关联。取第一角谐波后比值为 $U\tau$。两片给 $c$，单点与一片给 $v_R d$，两单点给 $v_R^2 g$。故三项都非负，且在 $|z|_\infty>L$ 的尾和为 $o(R^2)$，由 $v_R^{-2}\le R^3$ 和充分大的 $B$ 即得。

在 $|z|_\infty\le L$，对任一对所读的点集或任一单组，比较全格和删去 $Q_{4L}$ 出边的自由图。由[自由角删边上盖](../../../ising-to-o-n/work/xy-cft/stress/hole.md#回到删边)，记录的原密度至多为切后密度乘 $1+\eta_R$，其中可取 $\eta_R\le R^{-20}$。事实上记录和切口相隔至少 $L$，总点数分别为 $O(R^2)$ 和 $O(L^2)$。同样用逐点分片，付出的对数上界至多 $C(R^2 L^2 e^{-mL})^2$。先在大有限图上用，再作自由耗尽。记录的密度有连续正版本，故此上界也适用于指定同角值。

对单组全对齐值，原密度至少是切后密度，因为加边只提高全对齐密度。对双组的角平均，未除以两份单组密度时也有同一方向的不等式。后者可用两枚独立星形增权再取硬端，增权的角平均具有非负余弦系数，故随加边增加。于是两组联合密度在两角上的绝对差积分至多为 $2\eta_R$ 乘切后的两角平均积分。把单组分母放回，每一份第一谐波的绝对误差至多 $C\eta_R U_L$。此处 $U_L$ 是切后的比值。若切后 $\tau_L\ge1/2$，则 $U_L\le2U_L\tau_L$；否则由角度比较 $T_L\le2$，$U_L$ 至多为常数。因此每个误差只需常数加所比较的切后第一谐波。该步骤不需两片密度的统一上界。

记 $C_R^L,D_R^L,G_R^L$ 为上述三项切后求和再乘 $e^{mn}/R^2$ 的数，$C_R^\infty,D_R^\infty,G_R^\infty$ 为全格整面版本。以上比较给
$$
  |C_R^\infty-C_R^L|\le o(1)+C\eta_R C_R^L
$$
及另两项同式。其中 $o(1)$ 已计入 $v_R$ 和 $L^2/R^2$。要防止三份大数抵消，注意 $G_R^\infty\le C$，因为 $H_n\le\chi/(n+1)$ 且 $\chi\lesssim X_R$。而 $D_R^\infty\le\sqrt{C_R^\infty G_R^\infty}$ 由反射 Cauchy 得到。故 $G_R^L\le C'$，$D_R^L\le C'(1+\sqrt{C_R^L})$。若 (1) 成立，则 $C_R^L$ 必有界。于是 $\mathcal D_R^\infty-\mathcal D_R=o(1)$，可用 (4) 完成证明。
