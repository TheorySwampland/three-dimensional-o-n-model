# 两个二荷近纪录足以控制远端损失

**原格条件推导，待复核。** 取[单个增长纪录处的损失](record.md)的三维最近邻自由 XY、$\beta_\chi$、$g_t,b_t,d_t,\Gamma_t,U,x,v,G,G'$。固定 $3/2<\rho<3$ 与 $C_1\ge1$。称二进半径 $s$ 合格，若
$$
            b_l\le C_1(s/l)^\rho b_s\qquad (1\le l\le s) .
$$
本页不要求二荷磁化率刷新纪录。

## 结论

存在 $\xi>0$，使得若 $r,t$ 均合格，
$$
              c_*t\le r\le t/1000,\qquad d_t\le \xi d_r ,
$$
则在[同样的远端条件](record.md#结论)下仍有
$$
   \boxed{\qquad
     \int [G(U,U)-G'(U,U)]\,d\nu_{xv}
                  \gtrsim\operatorname{Av}_{i,j\in U} C(i+j-x-v).
    \qquad}                                                        \tag{1}
$$
$\xi$ 不依赖 $c_*>0$，末式常数允许依赖 $c_*$。只证 $r,t$ 充分大。下文证明合格半径上[两弱端时间 (5)](record.md#单个纪录内的两弱端时间)，关键是消去辅助偶极的实际值。原来 $\rho=5/3$ 时可以支付每枚偶极的额外幂，现在只给至多两枚留下的偶极付这一费用。

## 普通行下界

在任一合格 $s$，由[合格壳比较](../../embedding/association/residence-power.md#结论)及[二荷到普通纪录 (2)](../winding/record.md#两方向的纪录传递)，$X_s\asymp s^3g_s$，$X_l/X_s\lesssim(l/s)^{3-\rho}$，$g_l/g_s\lesssim(s/l)^\rho$ 于 $1\le l\le s$。$g,b$ 在 $s$ 的任意固定倍率可比。在边长固定倍 $s$ 的格块 $Q$ 内有
$$
        G(i,j)\asymp G_\infty(i-j),\qquad
        \sum_{j\in Q} G(i,j)\lesssim |Q|g_s
$$
由[六面扣除](history.md#完整内区的单点)，完整邻域取足够大的固定倍。

对任意 $y$，写 $A=\operatorname{Av}_{j\in Q}G(y,j)$，$n=|Q|$。取任一 $E\subset Q$，$|E|\ge c n$。用[背景为零的开迹](../../switch/background.md#定理)从 $y$ 到均匀的 $E$ 端，计 $Q$ 内的不同访问点数。因 $G(j,E)\asymp g_s$ 对 $j\in Q$ 一致，一访与二访给
$$
   c'(ng_s A)^2
    \le 4G(y,E)\sum_{j,k\in Q} G(y,j)G(j,k)G(k,E)
    \lesssim G(y,E)n^2 g_s^2 A .
$$
因此 $G(y,E)\gtrsim A$。现固定 $i\in Q$，令 $E=\{j\in Q:|j-i|\ge c's\}$，取 $c'$ 充分小。用从 $y$ 到 $i$ 的开迹只计 $E$ 内的访问。因 $G(j,i)\asymp g_s$ 于 $E$，有
$$
    c''(ng_s A)^2\le
          4 G(y,i)\sum_{j,k\in E}G(y,j)G(j,k)G(k,i)
                       \lesssim G(y,i)n^2 g_s^2 A .
$$
故
$$
                     G(y,i)\gtrsim G(y,Q) .                          \tag{2}
$$
两个步骤都只用普通行和。另有 $\operatorname{Av}_{j\in Q} G(i,j)^p\lesssim g_s^p$ 于 $1<p<3/\rho$，由 $g_l$ 比值逐壳求和。

## 消去已释放的辅助偶极

沿用[单纪录的分格](record.md#单个纪录内的两弱端时间)的 $A_Q,H_Q,Z_Q$、子格边长 $d$、$R=\max(1,s/d)$、$G_*=g_s R^\rho$、$B_*=b_s R^\rho$、$l=d/L'$，以及[同时交换两枚弱端](../../non-gaussianity/fourarm/pair.md#同时交换两枚弱端)的 $Z,P,m,k,e$。写正标记的下标集为 $I$，$|I|=k$，保护偶极为 $x_i-y_i$，$h_i=G(x_i,y_i)$。仍有
$$
       C\Big(\sum_{i\in I}(x_i-y_i)\Big)\gtrsim_m\prod_{i\in I}h_i,
                        \qquad h_i\gtrsim g_s.
$$
左输出由[分离字 (1)](../../non-gaussianity/twoplane/envelope.md#分离多点)至多 $C B_*^{m-q}G_*^{1+e-\varepsilon}$，如前文，可能的普通近对费用已按大格平均。$q$ 是所选正二荷位置数，$\varepsilon$ 是原普通正端 $a$ 被选的指标。以下证
$$
                \operatorname{av} C(P)
                   \lesssim_{m,L'} R^{12+3\rho} Z B_*^m g_s^e .
                                                                     \tag{3}
$$
右输出的正标签是每个 $i\in I$ 处的 $x_i$，其中 $q$ 处多一枚，另有可能的 $a$。负标签是未消掉的若干 $y_i$ 和两枚弱端。对每一个不与弱端相连的正位置 $x_i$，在披露保留链之后求和它的全部路径。若只有一枚正腿，任一伙伴 $y_j$ 的费用至多 $C h_i$，因为 $j=i$ 时正是原偶极，$j\ne i$ 时跨中心距离大于 $|x_i-y_i|_1$。若有两枚正腿，按[逐腿反射 (1)](../../large-charge/pointmirror.md)，
$$
       C(2x_i-y_j-y_l)\lesssim B_* h_i .
$$
确实放大到全格后两枚普通二点各至多 $C h_i$，最近距离至少 $l/16$，轴上二荷平方根由合格性至多 $C_{L'} B_*$。这里三点式的伙伴下标与分离距离互不相关。未保留的 $a$ 至多另付 $C G_*$。因此每枚释放的 $x_i$ 都能消掉它自己的 $h_i$。至多两枚保留的 $x_i$ 仅用 $h_i\gtrsim g_s$，故保留位置的求和权不变。

若两条弱链未去同一二荷，设去过的双荷位置数为 $j$。保留链按原切口的平均至多为 $C R^{12}g_s Z B_*^j$。设 $a$ 未被保留且出现在右输出的指标为 $\delta$，则保留的 $x_i$ 数为 $2-\varepsilon+\delta$。右输出已释放位置的费用除以原保护分母至多
$$
                 C B_*^{q-j}G_*^\delta g_s^{-(2-\varepsilon+\delta)} .
$$
乘保留项及左输出即得 $C R^{12+\rho(1+e-\varepsilon+\delta)} Z B_*^m g_s^e$。若两条弱链同去一枚二荷，则保留项为 $C R^3 B_* H_Q$，已释放位置除以分母至多 $C B_*^{q-1}G_*^\varepsilon/g_s$。故得 $C R^{3+\rho(1+e)} Z B_*^m g_s^e$。这证明 (3)。

取充分大的奇数 $m$ 使 $m(3-\rho)>15+3\rho$，再按[两种时间的分格](../../non-gaussianity/fourarm/pair.md#合并两种时间)选 $L'$。由 (3) 第 $d$ 层的分离项在计入子格数后，除以 $Z\Gamma_s^m$ 至多为 $C_{m,L'} R^{15+3\rho-m(3-\rho)}$，底层由 $\Gamma_s\gtrsim s^{3-\rho}$ 同样吸收。照原递推得
$$
                   \int Z_Q^2\,d\nu_{xv}\lesssim A_Q+H_Q .
$$
再以二次矩留盒并用 (2) 作两次背景开迹的输入，即按[同一合并证明](history.md#两根外腿的一访与时间)得到 $A_Q\lesssim H_Q$。所需分离三点在此合格尺度上仍由[有限普通桥](../../embedding/association/harmonic-bridge.md#结论)给出。

## 两尺度的使用

以上只须分别用于 $s=t,r$。前文的[实际远壳轴值 (7)](record.md#保留远处轴值)只用 $t$ 合格。[小格裂腿 (8)](record.md#小格内的真损失)另用 $r$ 合格且 $d_t\le \xi d_r$。于是 $\xi$ 依照该处及时间损失所需选得足够小，就得到 (1)，所用子格比例至少为 $c_*^3$。

以上也给[跨尺度比较 (4)](../twoleg/jump.md#局部要求与结论)的两项输入。该处的 Gram 步还可直接取二次下界。固定一枚满足远端要求的 $v$，$B(i,j)=C(i+j-x-v)$。在两份源 $x+v-i-j,v-w$ 间由[差向交换](../../large-charge/dipole.md#输入和交换)，
$$
     B(i,j) G(v,w)\le B(i,w)G(v,j)+B(j,w)G(v,i).
$$
在 $w\in U$ 上平均，$G(v,U)\gtrsim g_{\lfloor D/16\rfloor}$，$G(v,i),G(v,j)\lesssim g_{\lfloor D/16\rfloor}$，因此
$$
     \operatorname{Av}_{i,j\in U}G(i,j)B(i,j)
             \lesssim g_t\operatorname{Av}_{i,j\in U} B(i,j)
$$
只需内窗的普通行和。逐个良远端求和，代回该文 Gram 式，便可把 $\alpha$ 取二，跨档的严格负幂为 $-1/6$。
