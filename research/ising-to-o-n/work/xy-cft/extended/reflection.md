# 镜像两处的同时稀有把自由壁费用提高到近一次

**研究推导，待复核。** 三维最近邻零场临界自由 XY。固定[两端传递](../trial/rate.md)中的基点 $P$ 及
$$
                  3<\alpha<D(P).
$$
在所给邻域内部使用一份固定不动字母律 $q$ 和一段实际链 $p_j$，$j$ 增大表示变粗。设 $d\downarrow0$，$\mathscr L=\log(e/d)$，$1<\rho<2$ 固定。所用各层满足[加权比较 (1)](../trial/weight.md)，$\kappa$ 可预取充分小，所需层数和到访问右端的余量按[内部固定参照](../trial/rank.md#从基点到内部固定参照)选，允许任意预定的 $O(\mathscr L)$ 步。下面只用这几项输入，不用该页的谱区间和最后的选参。此处 $q$ 固定，故[有限磁带的高矩](../multiplication/weak.md#固定带以上的预测)的常数可依赖于它。

长度采用所讨论这一层的格胞边长为一。$m_s$ 仍取[四倍自由盒下的壁一阶](../screen/crossbox.md)，即以实际原格边长乘 $s$，作整格取整。对字母的读数先给真角平均私有数，反射时两处私有数独立。下文 $s$ 都远大于一，整格取整可用固定倍的半径余量。

## 结论

固定任意小的 $\eta>0,z>0$，以及固定 $a_0$ 足够大，能盖住[加权比较](../trial/weight.md)的读数半宽。预选 $\kappa>0$ 充分小。对于任一当前层上支在半宽 $\mathscr L^{a_0}$ 盒中的 $0\le V\le1$，若
$$
            p_j(V),\,q(V)\le d^{\rho-\kappa},
$$
则在这层的**真实原格**上有
$$
              \boxed{\quad m_{d^{-z}}(V)\le C d^{\rho-\eta}.\quad}  \tag{1}
$$
只须当前层向细端另留 $C_{\alpha,\eta,z}\mathscr L$ 步。没有假设 $V$ 自身是似然比异常的指标。$q(V)$ 的条件用于压低同一个读数和其镜像同时出现的参照概率。

办法是以两处镜像的乘积为整体，先用比较找到某一处细层的稀有读数。它即使和一侧完全共用私有数，仍与另一侧相距至少半个两点距离。所以仅需放弃较近的一侧。两份互离小盒可各自用上一步的壁界。最后用全格的单镜范数恢复壁界再继续。

## 已有起步界的向外传递

在[带高度误差的投影 (3)](../trial/rate.md#带高度误差的投影)的同一邻域中，若 $0\le X\le1$ 已支在半宽 $s$ 以内，$m_s(X)\le a$，写 $u=p(X)$。对 $w\ge 2s$，任意 $0\le G\le1$ 只读半宽 $w$ 外部，私有数与内部互离，有
$$
 \begin{aligned}
    m_w(X)&\le C\{u+(s/w)^\alpha a\}+d^M,\\
    p(XG)&\le C\{u p(G)+(s/w)^\alpha a\}+d^M.                      \tag{2}
 \end{aligned}
$$
这里及下文各半径比最多是 $d$ 的固定负幂，$M$ 可预选任意大。确实[两段传播](../trial/rate.md#两段传播)中从 $s$ 起直接用 $a$，无需占用起步的对数长度。完整预测传 $i$ 步后一阶至多 $C u+B^{-i\alpha'}a$ 加高度误差，$\alpha'>\alpha$。若尾步仍有 $B^{-i\alpha'}a>u$，以最后完整预测配外端即得两式。否则从 $B^{-i\alpha'}a\le u$ 的第一步开始只传余项，投影项配外端各多乘 $p(G)$，末余项至多 $C(s/w)^\alpha a$ 加高度误差。若 $a<u$ 可在开始以 $u$ 代替，或注意 $u\le C m_s(X)$。高度误差至多 $d^{-C}e^{-cT}$，$T/\mathscr L\to\infty$。不足一步时直接用 $m_w\le C m_s$。

两只小盒中心距 $u_*$ 时，取各自半宽 $u_*/32$ 的壁，私有数互离，联合期望至多为两壁一阶费用之积乘固定常数。用[互离盒的两刀比较](../analytic/remote.md#两只互离小盒)，先条件预测，再同时切出两只四倍自由盒即可。

## 幂次与归纳

缩小 $\eta$ 使 $\eta<\rho/4$。先固定
$$
   \rho/\alpha<y<\rho/3.
$$
选 $x>0$ 充分小，令 $c=(\alpha-3)x/16$，再选 $z_*>0$ 充分小，使
$$
 \begin{gathered}
    z_*<\min(z,x),\qquad (\alpha+6)z_*<c,\qquad
    3(x+2z_*)+12c<\eta/2,\qquad
    \alpha(y-x-z_*)>\rho.
 \end{gathered}
$$
最后取 $\kappa<\min(c,\eta/10,(\rho-3y)/4)$。设
$$
 \beta_j=\min(\rho/3+jc,\rho-\eta),\qquad
 n=\min\{j:\beta_j=\rho-\eta\}.
$$
在 $0<z_0<z_1<\cdots<z_n<z_*$ 任取固定序列，置 $s_j=d^{-z_j}$。以下 $j$ 只是归纳号，实际字母层另记。令
$$
       k=\lceil x\log_b(1/d)\rceil,\qquad
       H=b^k\asymp d^{-x},\qquad R=\lfloor d^{-y}\rfloor .
$$

归纳命题是对向细端另有 $jk$ 步的每一层、每一个符合本页条件的 $V$ 有 $m_{s_j}(V)\le d^{\beta_j}$，另需加权比较所留的共同步数。$j=0$ 时直接由[全格二阶起步](../analytic/remote.md#任意三以下幂)的证明，或[单镜到整壁 (11)](../screen/crossbox.md#任意幂的传递)，得 $m_{s_0}(V)\le C(\sqrt{p(V)}+d^{10})$。这是所需上盖。归纳步只用当前层和再细 $k$ 步那一层的旧结论。

## 一对镜像与细层读数

现有第 $j$ 步，记 $\beta=\beta_j$，$s=s_j$。给当前层的 $V$ 取一张镜，镜距 $h$ 是格胞边长的整数倍，且
$$
         d^{-(z_j+z_{j+1})/2}/2\le h\le 2s_{j+1}.
$$
这里 $h$ 的数值按当前格胞计。将中心平移到格胞中心，镜面通过格胞中心。实际通道和初始报告[空间立方等变](../relative/step.md)，故真角平均后 $V$ 的反射正是另一处反射字母读数的真角平均。记
$$
                       F=V\,\theta_h V,\qquad f=p(F).
$$
在 $q$ 下，
$$
                              q(F)\le d^{2(\rho-\eta/2)} .          \tag{3}
$$
确实两处间隔与读数半宽的比值至少为 $d$ 的固定负幂。固定磁场低带每份系数可按 $C_\iota q(V)^{1-\iota}$ 支付，$\iota>0$ 任意小，截带以上用任意大固定幂乘二阶范数，见[固定侧两端估计](exterior.md#全部局部费用)。先取 $\iota$ 小再取高带即可。

再细 $k$ 步，以细胞为长度单位。令 $D=Hh$，两处现在相距 $2D$，支撑各在 $O(H\mathscr L^{a_0})=o(D)$ 内。把 $F$ 由该层按共同通道生成。在以第一处为中心的 $B_{8R}$ 上作[加权比较 (1)](../trial/weight.md)。记其中的细层读数为 $V_i$。由 $p(F)-q(F)=p(g_\Lambda F)+q(g_\Lambda F)$ 及 $|g_\Lambda|\le1$，得
$$
       f\le 2q(F)+C d^\kappa f+C p(F\mathbf1_O)
                           +C\sum_i p(F V_i)+C d^M .               \tag{4}
$$
$p,q$ 在此式中同时包括所用私有通道。参照侧只用一次 (3)，不用分摊其各项。

外圈 $O$ 在 $B_{2R}$ 外，$p(O)\le C d^{\rho-3y-3\kappa}=o(1)$。以整份 $F$ 在半宽 $4D$ 内作内端，[两端估计 (1)](../trial/rate.md)给
$$
     p(F\mathbf1_O)\le o(f)+ C\sqrt f (D/R)^\alpha+d^M
                    \le o(f)+C\sqrt f\,d^\rho+d^M .                \tag{5}
$$
所需空间大幂取到能盖过 $d^M$ 即可。下文 $o(f)$ 统一指 $o(1)f$。

### 近区只留较远的一侧

对 $|i|_\infty\le D d^{-z_*}$，取 $V,\theta_h V$ 中离 $i$ 较远的一枚，记为 $V'$。它与 $V_i$ 相距至少 $D$ 减两端支撑半宽。两端的私有数互离，可用两刀比较。较近一枚直接用一上盖。壁半宽可均取 $D/64$，对 $V'$ 即为原来格胞的 $h/64$，远大于 $s$。对 $V_i$ 用细层的 $s$ 起步。由两层的归纳假设及 (2) 得
$$
           p(F V_i)\le p(V' V_i)
              \le C d^\beta
                       \left(d^{\rho-\kappa}+d^\beta(s/D)^\alpha\right)
                     +C d^M .
$$
近区至多 $C d^{-3(x+2z_*)}$ 处。因 $\rho-\kappa-\beta\ge\eta-\kappa$，且
$$
            \alpha(x-z_*)-3(x+2z_*)>15c,
$$
得
$$
               \sum_{\rm near}p(F V_i)\le C d^{2\beta+10c}.         \tag{6}
$$
此处用到的是**不同格胞边长**上的同一归纳界，壁的实际原格半宽相同。

### 远区保留整对

余下按 $u\le|i|_\infty<2u$ 的二倍档，$u$ 从 $D d^{-z_*}$ 到 $C R$。以整份 $F$ 和 $V_i$ 为两端。前者对 $u/64$ 的壁用[真实二阶起步的传递](../trial/rate.md)，后者仍用 (2) 和归纳假设。一档至多
$$
     C u^3\left(f+\sqrt f (D/u)^\alpha\right)
                   \left(d^{\rho-\kappa}+d^\beta(s/u)^\alpha\right)
                    + C u^3 d^M .
$$
由于 $\alpha>3$，各档相加后 $f$ 的系数至多
$$
        C\big(R^3d^{\rho-\kappa}
                       + d^\beta s^\alpha D^{3-\alpha}\big)=o(1).
$$
$\sqrt f$ 的系数至多
$$
       C\big(D^3 d^{\rho-\kappa}
                      + d^\beta s^\alpha D^{3-\alpha}\big)
                                      \le C' d^{\beta+10c}.
$$
第一项仍按 $D\le C d^{-x-z_*}$ 支付，第二项用 $D\ge d^{-x}$。这里若把整对拆开只留一处，最远档会多付一项不允许的体积费用。

## 恢复单端的一阶壁界

合并 (3)–(6) 与远区，取 $M$ 足够大，可吸收 $o(f)$，得
$$
       f\le C d^{2\beta+10c}+C\sqrt f\,d^{\beta+10c},
       \qquad
                      t_h(V)=\sqrt f\le C' d^{\beta+5c}.           \tag{7}
$$
左边 $t_h$ 是真角平均后在**全格**的一张镜的范数。所有中间原格镜距只要不小于 $d^{-(z_j+z_{j+1})/2}$，可向内取整到上述格胞整数镜，因[整格镜范数非增](../analytic/remote.md#任意三以下幂)。较小镜距的界直接取一。在[单镜到整壁 (11)](../screen/crossbox.md#任意幂的传递)选幂 $A$ 大到 $A(z_{j+1}-z_j)/2>10$，于是
$$
            m_{s_{j+1}}(V)\le C_A(d^{10}+d^{\beta+5c})
                                  \le d^{\beta_{j+1}}
$$
对充分小的 $d$ 成立。归纳完毕，再用 $m_{d^{-z}}\le C m_{s_n}$ 得 (1)。

步数 $n$ 只依赖预定参数。自由壁从未被赋予真实律的条件概率下界。提高指数的是在真实全格上的两处镜像，镜像平方在比较时才由共同细层通道读出。
