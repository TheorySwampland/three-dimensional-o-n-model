# 宽二荷纪录下保留整份真空圈占用

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限整数 $N\ge3$，采用[偶周期磁化率端点和周期极限态](../continuation/README.md#阈值态与单位)。令 $b_l^2=\nu(z_0^2\bar z_{le_1}^2)$，$z=s^1+\mathrm i s^2$。考虑任意无穷二进半径列满足
$$
     b_l\le C_0 (R/l)^\rho b_R\quad(1\le l\le R),\qquad 1<\rho<3 .
$$
这里容许二荷两点的极限核在零附近不可积。将[连续占用表](../coloring/limit.md#同一份编号)的平方和改成充分高的幂，仍能完整读取一枚圈穿过分离区域时的各阶时间。前半不要求 W。后半在 W 下给出这类时间的指数矩。

## 高次和

沿用[给定全色总时间的无色真空圈](../insert/sample.md#真空圈的大小)，包括零步圈。记每枚圈 $\gamma$ 的实际时间为 $T_i^\gamma$，每个格点有 $\sum_\gamma T_i^\gamma=1$。置
$$
 L_{\gamma,R}=\frac1{R^3 b_R}\sum_i T_i^\gamma\delta_{i/R},
       \qquad S_{k,R}(v)=\sum_\gamma L_{\gamma,R}(v)^k .
$$
固定 $R$ 先取充分大的偶周期体积，亦可对实际圈表取热力学聚点。下列估计只对每个固定阶及固定紧区要求充分大体积，沿可数个测试作对角选取。

固定整数 $k$ 满足 $k(3-\rho)>3$。对边长 $s\in[1/R,1]$ 的任一宏观立方盒 $Q$ 及固定 $p\ge1$，
$$
       \boxed{\qquad
           \|S_{k,R}(\mathbf1_Q)\|_p\le C_{p,k}s^{k(3-\rho)} .
              \qquad}                                                \tag{1}
$$
对任一固定紧区也有常数界。沿共同子列，可以对各圈同时编号、允许补零，取得可数份无原子局部有限正测度 $(L_\gamma)$。对任意固定紧支连续窗的有限列表，各圈窗积分表按相同编号在 $\ell^k$ 内联合依分布收敛，且
$$
            \mathbb E\Big(\sum_\gamma L_\gamma(Q)^k\Big)^p
                           \le C_{p,k}^p s^{pk(3-\rho)} .            \tag{2}
$$
这些结论也对满足条件的各 $k$ 同时成立。

### 带圈编号的分格

记 $b=b_R$，$B(d)=\max_{1\le l\le d}(l/d)^\rho b_l$，则 $B(d)\le C_0 b(R/d)^\rho$ 且 $B(d/H)\le H^\rho B(d)$。在边长 $d$ 的格胞 $J$ 中记
$$
      t_\gamma(J)=\sum_{i\in J} T_i^\gamma,\qquad
      A(J)=\sum_\gamma t_\gamma(J)^k.
$$
只需 $p$ 为正整数、$d\le R$ 为二进数。断言 $\|A(J)\|_p\le C_{p,k} d^{3k}B(d)^k$。

展开 $A(J)^p$，每个有序 $p$ 元组允许重复圈。对给定元组的每份按其在 $J$ 内的时间权独立有放回取 $k$ 点，零权项略去。取足够大的固定二次幂 $H=H(p,k)$。若 $d\ge H$，考虑 $kp$ 点互距均至少 $d/H$ 的事件。

* 当此事件的条件概率至少一半时，只计这些分离表再乘二。固定点表后，按元组的圈相等关系分成至多 $p$ 个不同圈，每个圈至少有 $k$ 枚标记。由[指定真空圈 (2)](../insert/sample.md#真空圈的大小)，固定每圈的循环次序是[一份编号配对](../permutation/vacuum.md#圈的测度)乘每圈 $N/2$。全部点互异，无同点自配。[指定配对的分离高荷界 (1)](../armmass/commonthird.md#结论)在每点取二荷，给 $C_{p,k} B(d/H)^{kp}$。循环次序和圈相等关系的数目只依赖 $p,k$。故这部分的期望至多 $C_{p,k}d^{3kp}B(d/H)^{kp}$。
* 否则必有一个编号的时间在某个边长 $d/H$ 的子胞 $J'$ 至少占其在 $J$ 内总量的 $c/(kp)^2$。确实固定任一抽样点，其半径 $d/H$ 的邻域只遇有界个子胞，对全部抽样点对用并集界即可。将这一份的 $k$ 次幂改为子胞内的幂，放开其它各份的圈编号。这部分的总权至多
  $$
             C_{p,k}\sum_{J'} A(J')A(J)^{p-1}.
  $$

取期望，后项用 Hölder。由 $x^p\le a^p+c x^{p-1}$ 蕴含 $x\le a+c$，得
$$
  \|A(J)\|_p
    \le C_{p,k}d^{3k} B(d/H)^k + C_{p,k}\sum_{J'}\|A(J')\|_p .
$$
除以 $d^{3k}B(d)^k$，递推系数和至多 $C_{p,k}H^{3-k(3-\rho)}$，可取到小于一半。$d<H$ 时 $A(J)\le d^{3k}$ 且 $B(d)\ge b_1 d^{-\rho}$，完成归纳。取整后用固定个格胞覆盖即得 (1)。较大固定紧区分成有界个宏观单位盒，用 $\ell^k$ 三角不等式。

### 细小圈与长圈

对固定紧盒 $K$ 和 $0<\delta\le1$，有
$$
 \limsup_R\mathbb E\sum_{\operatorname{diam}(\gamma)\ge\delta R}
                         L_{\gamma,R}(K)\le C_K\delta^{-\rho}.        \tag{3}
$$
直径取在格点单位中。确实付一枚时间开根，圈从该点至少要触及距根 $\lfloor\delta R/4\rfloor$ 的六个坐标面之一。由[反射图的根闭迹 (4)](../../continuity/real-wick.md#反射图和二阶球谐)及[一次开根的换算](../insert/sample.md#真空圈的大小)，每点费用至多 $C_N b_{2\lfloor\delta R/4\rfloor}$，求和后用纪录即可。有限周期先取相应镜面和其对面，最后送体积。

短于此直径的圈若碰到 $K$，其在 $K$ 内的全部时间落在某个网格盒的固定倍放大中。由 (1) 覆盖得
$$
 \limsup_R\mathbb E
         \sum_{L_{\gamma,R}(K)\le a}L_{\gamma,R}(K)^k
          \le C_K\big(\delta^{k(3-\rho)-3}+a^{k-1}\delta^{-\rho}\big).
                                                                    \tag{4}
$$
取 $\delta=a^{1/(3-\rho)}$ 给 $O_K(a^{k-3/(3-\rho)})$。这里长圈只用了 (3)，短圈才需要 $k$ 严格超过门槛。

### 共同编号与单圈的测度

取可数个非负紧支连续窗 $v_j$，逐个支配一列穷竭紧盒的指标。在有限图上按 $u_\gamma=\sum_j c_jL_{\gamma,R}(v_j)$ 降序编号，$c_j>0$ 充分小。由 (1) 和三角不等式，可使 $\sum_\gamma u_\gamma^k$ 全部固定阶矩一致有界，各充分大的 $k$ 共用一次选取即可。具体地，取各窗在 $\ell^k$ 后再取概率 $L^p$ 的一致范数，令第 $j$ 个系数乘上 $k,p\le j$ 的这些范数至多 $2^{-j}$，初始有限项单独保留。对每个 $K$ 和 $a>0$，若 $M$ 号以后还有 $L_{\gamma,R}(K)>a$，则 $\sum_\gamma u_\gamma^k\ge M(c_j a)^k$，其中 $v_j\ge\mathbf1_K$。先截断此事件，再用 (4) 及 (1) 的高矩，得
$$
           \lim_{M\to\infty}\limsup_R
                \mathbb E\sum_{\gamma>M} L_{\gamma,R}(K)^k=0 .
$$
各编号的局部测度按紧盒质量界取共同聚点。尾界给出所述 $\ell^k$ 收敛。(2) 用略大开盒及下半连续性。用网格尺度 $s$ 的盒覆盖 $K$，(2) 给所有编号在其中各原子的质量 $k$ 次幂之和期望至多 $C_K s^{k(3-\rho)-3}$。故几乎处处各编号都没有原子。

现在固定两个相距至少 $d>0$ 的非负紧支连续窗 $v,w$，下文 $d\le1$。用下式定义在 $(x,y,L)$ 上的有限测度
$$
       \Lambda_R=\mathbb E\sum_\gamma
             v(x)w(y)L_{\gamma,R}(dx)L_{\gamma,R}(dy)
                                            \delta_{L_{\gamma,R}} .
$$
则 $\Lambda_R$ 弱收敛到用 $(L_\gamma)$ 代替的 $\Lambda$，并保留任意固定多枚额外时间标记的联合测度，额外位置限制在紧区时按连续紧支测试取极限。确实，取包含全部位置的紧盒 $K$，$L_{\gamma,R}(K)\le a$ 的项由 (3) 给 $O(a^{1+p}d^{-\rho})$，其中 $p$ 为额外标记数。其余项之和有各阶一致矩，因为
$$
     \sum_{\ell_\gamma>a}\ell_\gamma^{p+2}
          \le (1+a^{-k})(1+\sum_\gamma\ell_\gamma^k)^{p+2},
       \qquad \ell_\gamma=L_{\gamma,R}(K).
$$
故仍可用编号尾事件截断，再逐编号传递。无原子性说明全部标记的极限测度在位置碰撞对角上均无质量。没有分离窗要求时，同样可传递一枚圈上至少 $k$ 枚时间标记的联合测度，用 (4) 处理细小圈。

## 割开跨越固定距离的圈

下文加上 W，取[宽纪录的磁链](../tensor/apply.md#结论)子列。调用磁链时可用任一介于 $\max(3/2,\rho)$ 和三之间的指数，其余估计仍取原 $\rho$。确实由 $2\alpha^2G^2\le K$、二荷轴值纪录及 $G$ 的径向性，磁核 $G$ 在单位球内至多为 $C|x|^{-\rho}$，单位球外有界。对非负有界紧支窗 $f$，记
$$
             A_f=\sup_x\int G(x-u) f(u)\,du .
$$
对上述两窗和整数 $p\ge0$，
$$
 \boxed{\quad
     \int L(f)^p\,d\Lambda
        \le C^{p+1}p!\, d^{-\rho}\|v\|_1 A_w A_f^p .
       \quad}                                                        \tag{5}
$$
$f$ 连续时这也是同一子列上 $\Lambda_R$ 的相应极限。没有要求 $\int G^2 w$ 有界。

事实上，考虑 $m\ge2$ 个互异位置，取其中两点间距至少 $d$。在两点间差最大的坐标上，点表把这段距离分成至多 $m-1$ 个小段，至少一段长 $\ge c d/m$。在该段内部切开，跨割的任意边都有此距离下界，故总电导至多 $C m^{2+\rho} d^{-\rho}$。用[电阻加权 (1)](tree.md#逐表的树和)，每条跨割边的有效电阻至少为总跨割电导的倒数，因给定该边单位电势差时可在两侧分别取一和零作能量上界。每个全表单圈删去一条跨割边后为树，其余电阻乘积至少为生成树和 $\tau$ 的倒数。因此单圈全部次序之和的密度上界为
$$
                    C^m d^{-\rho}\tau .                             \tag{6}
$$
这里 $m^{2+\rho}$ 和开圈常数均已收入 $C^m$。按[逐表上界传给密度](diagram.md#高次项)先在分离域使用，再由上一节去对角。取 $m=p+2$，$v$ 处为根，自叶向根积分 $\tau$ 的每棵树，$w$ 处付 $A_w$，其余非根付 $A_f$。树数至多 $m^{m-1}\le C^{p+1}p!$，即得 (5)。

特别，置 $\Phi(r)=\alpha\widehat G(r^{-1} e_1)$。对 $0<r\le1$，
$$
      \sup_r\int\exp\!\left(c\,\frac{L(B(x,r))}{\Phi(r)}\right)
                                         d\Lambda<\infty .           \tag{7}
$$
将 $v$ 按 $r$ 盒切开，$f$ 取各盒同心固定倍放大的指标，则 $A_f\lesssim\Phi(r)$，见[正 Yukawa 混合的球积分](tree.md#局部时间与柱内时间)。按 (5) 相加后 $\|v\|_1$ 不变。这也给出该文[细柱矩 (5)](tree.md#局部时间与柱内时间)在宽纪录、分离的 $v,w$ 上的版本。具体用
$$
  f=b_z^i,\quad
  v\ \text{改为}\ v b_z^i/\ell_i,\qquad
  A_f\lesssim \delta_i^{-2}\Phi(\delta_i)
                         +\int_{\delta_i}^{\ell_i}G(t e_1)\,dt .
$$
对 $z$ 积分时各根窗的一范数恰合为 $\|v\|_1$。固定 $i,p$ 时，$z$ 积分后的额外测试连续有界，可先在 $\Lambda_R$ 取极限。

## 不加两窗的高次尾

对任一半径 $0<r\le1$ 的球 $B_r$，由同一割集和 $k(3-\rho)>3$ 得
$$
 \boxed{\quad
     \mathbb E\sum_\gamma L_\gamma(B_r)^k
                    \exp\!\left(c\,\frac{L_\gamma(B_r)}{\Phi(r)}\right)
                             \le C_k r^{k(3-\rho)} .
       \quad}                                                        \tag{8}
$$
取 $m=k+p$ 个标记在 $B_r$，按表直径 $D$ 取二进档，$0<D\lesssim r$。以 $D$ 的固定倍数代入 (6)，$D>1$ 时用一。根点付 $C r^3$。树上其余边长都至多 $C D$，任选 $k-1$ 条非根点的父边各付 $\int_{|u|\le C D}G(u)\,du\lesssim D^{3-\rho}$，其余 $p$ 条各付 $C\Phi(r)$。故直径和至多
$$
     C^m r^3\Phi(r)^p
          \sum_{D\lesssim r} D^{(k-1)(3-\rho)-\rho}
                  \lesssim_k C^m r^{k(3-\rho)}\Phi(r)^p .
$$
这里还未乘树数，后者至多 $(p+k)^{p+k-1}\le C_k^{p+1}p!$。按 $p$ 求和即得 (8)。

本页没有使 $\sum_\gamma L_\gamma(K)^2$ 在二荷不可积时有限，因而不能直接对全部圈作独立染色并用局部二阶均方和定义二荷场。(7)、(8) 都在固定阶传极限后求和，没有把格点指数矩与格距极限交换。
