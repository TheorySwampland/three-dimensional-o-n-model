# 一张真角表上的镜奇预测及位置差分

**原格推导，待复核。** 沿用[单镜的尺度纪录](mirror.md)的三维零场自由 XY、$\beta_\chi$ 和记号。本页把第一个单镜读数换成一整张有号表，使给出全部远端角后再选本地读数也能取得相同的增益。无 W。

## 任意有限表

对任意有限组 $F_j\in\mathscr C_r$，写 $H_F=\sum_j|F_j|$。当 $R\ge16r$ 时，
$$
    \boxed{\quad
       \sum_j[t_R(F_j)+m_R(F_j)]
                    \lesssim \frac rR\frac{b_R}{b_r}
                                \|H_F\|_{L^6(\nu_r)} .
       \quad}                                                       \tag{1}
$$
只对 $m_R$ 求和时，$R\ge2r$ 即可。常数与表的长度无关。

取 $w(r,h)=(h/r)b_r/b_h$。在[单镜纪录](mirror.md#用单镜取纪录)中改取
$$
 A_1(T)=\sup\left\{w(r,h)\sum_j t_h(F_j):
                 16r\le h\le Tr,\quad \|H_F\|_{L^6(\nu_r)}\le1\right\},
$$
仍先限有界读数。对每对反射盒同时切出各自 $Q_{8r}$ 的自由参考。[两盒删边](../smoothing/sum.md#两个比较)给 $t_h(F_j)\le C E_{\nu_r}|F_j|$，故每个 $T$ 上的上确界有限。若 $A_1$ 无界，取半最优纪录，记 $a=\sum_j t_h(F_j)$。有 $h/r\to\infty$ 且 $w(r,h)a\to\infty$。对固定格块的[切向差](../mirror/fixed.md#法向和半空间)先对 $j$ 求和，右侧只付全格 $E H_F$，故 $r\to\infty$。

这时对任意 $s\ge r$、$h/3\le l\le h$ 且 $16s\le l$，任一表 $Z_j\in\mathscr C_s$ 满足
$$
           \sum_j t_l(Z_j)
              \lesssim w(r,s)\,a\,\|H_Z\|_{L^6(\nu_s)} .             \tag{2}
$$
按 $H_F>B$ 同时截掉各项的尾。$H_F$ 在三道反射下均偶，故截后保持对称性。将被截去的表按[三维稀疏平移](mirror.md#大值先作稀疏平移平均)同时平移求平均。对平均后的 $H_Z$，上盖就是 $H_F\mathbf1_{\{H_F>B\}}$ 的相同平移平均，所以该处 (6) 不变。各项的位移差按该处 (5) 及 (2) 求和，费用至多为 $C(dr/h)a$。先选 $d$ 再选 $B$，故各处乘 $\mathbf1_{\{H_F\le B\}}$ 后的表 $G$ 满足 $\sum_j t_h(G_j)\ge a/2$。

取 $V_j=p_{2r}(G_j)$，仍有 $H_V\le B$。整表可用固定磁分箱逼近。确实按[单盒的密度逼近 (5)](../aperture/cube.md#两张表同时保留)，一端取 $Q_{2r}$ 的外部及其靠内薄层上的分箱 $U$，另一端取 $Q_r$，则
$$
          E\sum_j |V_j-E[G_j\mid U]|\le
                  B\|K-E_{\rm prod}(K\mid U,s_{Q_r})\|_{1}.
$$
这里 $K$ 为这两组角型对边缘积的密度。可取固定有限磁分箱使右侧上极限任意小，左侧所积函数支在 $Q_{3r}$、界为 $2B$。在 $\nu_{3r}$ 下因此仍有任意小的六阶误差，由[反向一致可积性](../smoothing/box.md#定理)即得。

对 $U$ 每个字母 $u$，以固定磁多项式逼近其指标再作对称投影，记为 $P_{r,u}$，做法见[有界部分的逼近](mirror.md#有界部分只留固定阶磁窗)。写 $c_{j,u}=E[G_j\mid U=u]$，零质量字母取零。由于 $\sum_j |c_{j,u}|\le B$，对任意 $\eta>0$ 都可沿子列使
$$
      \left\|\sum_j\left|V_j-\sum_u c_{j,u}P_{r,u}\right|\right\|_{L^6(\nu_{3r})}
                    \le\eta .
$$
由 (2) 及单镜的[已证标量界](mirror.md#结论)，得到
$$
      a/2\le \sum_j t_h(V_j)
                \le C\eta a+B\sum_u t_h(P_{r,u})
                \le C\eta a+C_{B,\eta}/w(r,h).
$$
每枚固定多项式在 $\nu_{3r}$ 有一致六阶界。先取 $\eta$ 小再沿纪录取极限得矛盾，故 (1) 中的单镜结论成立。

在[单镜到整壳的传递 (11)](../screen/crossbox.md#任意幂的传递)中取起始半径 $16r$，传递幂 $b>5/2$。每个 $j$ 的最大值先按二进 $h$ 分组，一组以内用 $t_h$ 的单调性上盖，再对 $j$ 求和。首项有 $\sum_j m_{16r}(F_j)\le C E_{\nu_r}H_F$，其余项至多
$$
              C\sum_{h=32r,64r,\ldots\le R}
                    (2h/R)^b w(r,h)^{-1}\|H_F\|_{L^6(\nu_r)}
                         \lesssim w(r,R)^{-1}\|H_F\|_{L^6(\nu_r)} .
$$
$2r\le R<32r$ 时直接切出小盒。证明了整壳结论。

## 先给出完整外端

设 $X_x$ 为刚性平移后 $x+Q_r$ 的真角，$Y$ 是从 $\partial Q_R$ 起往外的完整角型。用 $\mathcal P$ 表空间 $M$ 奇及两次内部反射偶的投影。$\Delta^\beta$ 沿 $x$ 在原格作位置差分，$k=|\beta|$。在全格或 $Q_{4R}$ 的原格自由参考中，对每个 $1\le q<\infty$ 有
$$
 \boxed{\quad
 \left\|\sup_{\substack{|x|_\infty\le R/32\\ |f|\le1}}
      \left|E[\Delta^\beta(\mathcal P f)(X_x)\mid Y]\right|
                   \right\|_q
          \lesssim_{\beta,q}
             R^{-k}\frac rR\frac{b_R}{b_r} ,
          \qquad R\ge C_\beta r .
 \quad}                                                             \tag{3}
$$
这里 $f$ 取任意 Borel 函数。也可把 $M$ 奇换成空间中心反演奇。额外私有噪声可先积分掉。给出的 $Y$ 再做任意处理，只会降低左端。

以下逐项给出[位置差分](../channel/spacing.md)及[后验矩](../channel/power.md)所需的替换。记 $w(r,s)=1$ 于 $s<r$，在 $s\ge r$ 仍取上述权，$\zeta=5/2-\alpha$。于是
$$
           w(r,t)/w(r,s)\lesssim(t/s)^\zeta
                           \quad(1\le s\le t).                     \tag{4}
$$
取任意有限划分 $D_j$，$F_j=\mathcal P\mathbf1_{D_j}$，有 $H_F\le1$。由 (1) 及[空热段上的谱锥差分 (5)](../channel/spacing.md#位置差分与反射范数)，对 $h\ge C(k+1+r)$ 有
$$
           \sum_j t_h(\Delta^\beta F_j)
                   \lesssim_\beta h^{-k}/w(r,h).
$$
按[二进求和 (6)](../channel/spacing.md#只按二幂求和一次)传回外壁。该处的 $r_0\asymp_\beta r$ 取充分大，首项 $\sum_j m_{r_0}(\Delta^\beta F_j)\le C_\beta r_0^{-k}$ 正是该处固定倍率下未作对称投影的整表界再取有限投影。其余项用 (4) 及传递次数 $b>k+\zeta$。得
$$
                 \sum_j m_R(\Delta^\beta F_j)
                         \lesssim_\beta R^{-k}/w(r,R).
$$
平移后先投至局部半径 $\lfloor R/2\rfloor$ 的壳，切出相应四倍自由盒。取生成角表的划分极限，即在所需位置及稍大区间得到 (3) 的逐点一阶矩。

最后用[位置平均再恢复点值](../channel/power.md#先控制给定同一张壁后整组位置的和)。在该文的 $A_n$ 定义中把 $(n/r)^\alpha$ 换成 $w(r,n)$。子盒的递推系数由 (4) 至多为 $C K^{\zeta-3}$，且一阶矩已有界。因 $\zeta<3$，仍得到位置平均的任意阶矩。对位置卷积尺度 $s$，该文 (5) 右端换成 $C s^{-k}/w(r,s)$，(6) 右端换成 $C R^{-k}(s/R)^b/w(r,R)$。因此[分档插值](../channel/power.md#同时使用低阶大矩和高阶小矩)中只须 $b>(2q-2)(k+\zeta)$ 且 $b>k+1$。求和后在稍小区间应用离散 Sobolev 界，即得 (3)。
