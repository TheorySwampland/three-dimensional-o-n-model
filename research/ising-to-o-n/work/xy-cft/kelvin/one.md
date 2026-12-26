# 任意伸缩协变子列的同号点裂只留一次

**研究推导，待复核。** 三维最近邻零场铁磁 XY 固定 $\beta_\chi$ 的无限自由态。取任一非高斯伸缩协变的磁场标度子列。复二点为 $G(x,y)=|x-y|^{-q}$，$0<q=2\Delta<3$，无接触。则
$$
  \boxed{\qquad
        d=1,\qquad H_*(w)=1+w,\qquad A_k=0\quad(k\ge2).
         \qquad}                                                     \tag{1}
$$
$A_k$ 是[同号磁腿的强反射点裂](../drift/collision.md)。没有假设高阶共形、全格距极限、二点局部平方收敛或实现子列上原格二点的历史幂界。与[可积平方的证明](exclusion.md)相比，下面不用给定标重叠赋予欧氏二阶矩。与[长闭圈的端点证明](../endpoint/strict.md)相比，下面只用一枚探针的条件开迹响应，长闭圈不需估计。

## 固定一块微扰，另一块只测一次

反设 $d\ge2$。用[互补正端](exclusion.md#两个互补的正端)，$s=\sqrt{1-1/d}$，$x=0,y=e_1,p_R=e_1/2+R e_2$。给定支撑互离的中板非负光滑窗 $f,g$，取[保留一块宏观剂量的端转移](dose.md)。两个小端的剂量分别为 $T,-T$，$T\ge1$。只在 $f$ 放
$$
                 J_h(t)=e^{tQ_h(f)}/\mathbb E e^{tQ_h(f)}
                              \qquad (|t|\le t_0).
$$
分母是未附外腿及两处小端的独立真空。以 $*$ 表示该文的极限次序，先固定 $T,R,t$。记
$$
 \begin{aligned}
    z(t)&=\limsup_*\mathcal A_h(J_h(t)),&
    r(t)&=\limsup_*|\mathcal A_h(J_h(t)Q_h(g))|,\\
    z_0&=\mathcal A(1),& z_1&=\mathcal A(Q(f)),\\
    r_0&=\mathcal A(Q(g)),& r_1&=\mathcal A(Q(f)Q(g)).
 \end{aligned}
$$
$z_0,z_1,r_0,r_1$ 为无新剂量时的连续场读数。由格点折叠正性和[单块余项 (1)](dose.md#要估计的读数)，
$$
        0\le z(t),\qquad |z(t)-z_0-t z_1|\le C t^2,\qquad
                  |r_0+t r_1|\le r(t)+C t^2 .                       \tag{2}
$$
常数在完成全部端转移以后与 $R,T$ 无关。这里并未要求有新剂量的格点量有唯一聚值。由于第一式对两种符号的 $t$ 都成立，
$$
           |z_1|\le C'\sqrt{z_0},\qquad z(t)\le C''(z_0+t^2)
                                                                        \tag{3}
$$
在 $0\le z_0\le t_0^2$ 时成立。确实 $z_0>0$ 时取 $|t|=\sqrt{z_0}$，$z_0=0$ 时送 $t$ 至零。此处不要求有限 $R,T$ 下内部荷守恒已经消去一次项。

## 一枚互离探针的严格增益

按[开迹一阶响应 (1)](../endpoint/perturb.md#一阶响应与总质量)，
$$
                         r(t)\le \sqrt{z(t)}\,\omega(z(t)),
                      \qquad \omega(u)\to0\quad(u\downarrow0).
$$
该文的单块转移输入由[反射向量替换](dose.md#在截断主项中逐端替换)对正剂量图给出，逐点固定附加的有限表即可。为明确可取的正幂，在其[短对角二阶尾界](../endpoint/perturb.md#短对角和一阶尾)中，三点互距至少 $\epsilon$ 时的积分常数可取 $C\epsilon^{-2q}$，因为三点最多有两条短边，在端转移后逐个互异位置用 $G$ 即可。于是对 $K\ge1$ 有
$$
          r(t)\le K z(t)+
                C\sqrt{z(t)}(\epsilon^{3-q}+\epsilon^{-2q}/K)^{1/2}.
$$
取 $\epsilon=K^{-1/(3+q)}$，$K=z(t)^{-(3+q)/(9+q)}$，得
$$
                    r(t)\le C z(t)^\beta,\qquad
                    \beta=6/(9+q)>1/2                              \tag{4}
$$
于 $z(t)\le1$。零值按极限解读。这个增益只需无接触，因为二标的粗界仅有一次二点费用，三标先在**互异区域**上读取。

当 $z_0$ 足够小时，合并 (2)–(4)，再取 $|t|=\sqrt{z_0}$，得到
$$
       \boxed{\quad
        |\mathcal A(Q(f)Q(g))|\le C_{f,g,d}
                       \mathcal A(1)^{(3-q)/(2(9+q))}.
         \quad}                                                      \tag{5}
$$
这里 $|r_0|=r(0)$，$z_0=0$ 时用任意 $t\to0$。没有对带混合符号的两处插入作四阶绝对矩估计。

## 远端矛盾

先让 $T\to\infty$。由[互补端的矩阵 (5)](exclusion.md#带权的两端转移)，两边的连续读数趋于同一严格正常数乘
$$
     \mathcal L_R(F)=R^{2dq}
      \langle R_+(x)R_-^*(y)\bar A_d(p_R)\bar A'_d(p_R) F\rangle .
$$
再让 $R\to\infty$。[最高荷配对的三个系数](exclusion.md#两个互补的正端)为 $(-1,2,-1)$，故 $\mathcal L_R(1)\to0$，满足 (5) 的小量要求。于是
$$
                  \mathcal L_R(Q(f)Q(g))\to0 .
$$
这与[最高次实根整除留下的正奇项 (8)](exclusion.md#最高次整除留下严格正奇项)矛盾。那一计算只用分离磁矩和两处互离的窗，不用二点平方收敛，证得 (1)。

因此还得到 $a=b_2=0$，所有[中性偶极的对称点裂](../drift/neutral.md)也在反射空间中消失。特别对[非零全格距极限](../normalization.md)，三半端点 $q=3/2$ 将由[三次访问的融合](../endpoint/fusion.md)给出 $b_2>0$，故必有 $1/2<\Delta<3/4$。此处仍未从任意一份非高斯子列推出伸缩协变本身。
