# 固定双锥中可容许的负能量误差

**研究推导，待复核。** 仍取[同一精确尺度协变极限](dilation.md)，总空间维数为二，时间维数为一。把固定开双锥及其内部截断记为
$$
 \mathcal O=\{(t,y): |t-1|+|y|<1\},\qquad
 \mathcal O_\epsilon=\{(t,y): |t-1|+|y|<1-\epsilon\}.
$$
$D$ 是中心在**下锥尖零点**的伸缩生成元，$H$ 是物理能量。考察局域酉 $U\in M(\mathcal O)$，要求它在平移与伸缩的共轭作用下范数光滑。写
$$
   \mathcal D(U)=\langle U\Omega,D U\Omega\rangle,\qquad
   \mathcal H(U)=\langle U\Omega,H U\Omega\rangle .
$$

## 结论

若[未来锥伸缩正性](dilation.md#判据)失败，则存在 $c,C>0$，使每个充分大整数 $n$ 都有 $U_n\in M(\mathcal O_{c/n^2})$，且对 $U_n$ 和 $U_n^*$ 同时满足
$$
       \mathcal D\le -cn,\qquad 0\le\mathcal H\le C n^3 .               \tag{1}
$$
因此下列任一上界便足以推出全部磁矩共形。

* $\sup_{\mathcal H(U)\le E}[-\mathcal D(U)]_+=o(E^{1/3})$，在固定 $\mathcal O$ 内取上确界。
* $\sup_{U\in M(\mathcal O_\epsilon)}[-\mathcal D(U)]_+=o(\epsilon^{-1/2})$。也可只对 $\mathcal H(U)\le A\epsilon^{-3/2}$ 取上确界，要求对每个固定 $A$ 成立。

可将 $-\mathcal D(U)$ 换成 $-\mathcal D(U)-\mathcal D(U^*)$，能量截断同时施加到 $U,U^*$。因而在两种条件中任意固定次对数损失都是允许的。尚未在 XY 极限证明这些上界。

## 从自伴磁词到酉

有未来锥内一个自伴磁词多项式 $P$ 的伸缩读数严格负。取相对紧的开邻域 $O\Subset O'\Subset V$，使支撑落在 $O$ 内。[实词的逼近](local.md#实局域向量)给有界自伴 $A_j\in M(O)$，$A_j\Omega\to P\Omega$。将 $A_j$ 用平移和伸缩所成的有限维群沿实光滑紧支核作共轭平均，核支撑在把 $O$ 送入 $O'$ 的单位元小邻域。平均可取弱算子积分，值在 $M(O')$ 中，共轭群作用的范数导数只需对核求 $L^1$ 导数。固定核后，平均在真空上的向量随 $j$ 在 $D,H$ 图范数收敛。再缩小核，因 $P\Omega$ 的测试改变对群参数光滑，得到某个有界自伴且范数光滑的 $A\in M(O')$，其伸缩读数仍严格负。

取 $U=e^{i\lambda A}$，$D\Omega=0$，得到
$$
 \mathcal D(U^{\pm1})
      =\lambda^2\langle A\Omega,D A\Omega\rangle+O(|\lambda|^3).
$$
可在 $D$ 图范数中作 Taylor 展开，因为 $[D,A]$ 有界。固定充分小的非零实 $\lambda$，两读数均不超过某个 $-c_0<0$。

## 同时排放

将 $x\in\overline{O'}$ 写成 $x=\rho v$，$v\in\mathbb H^2$，其中 $0<a\le\rho\le b$，$v$ 离静止点 $(1,0,0)$ 的双曲距离至多 $R_0$。令 $l_n=\log n+L$，$L$ 充分大且固定，选 $n$ 个等角方向 $e_j$，使 Lorentz 变换 $\Lambda_j$ 把静止点送到
$$
            v_j=(\cosh l_n,\sinh l_n\,e_j).
$$
任意两个中心有
$$
       \cosh d_{\mathbb H}(v_i,v_j)
          \ge1+2\sinh^2 l_n\,\sin^2(\pi/n).
$$
可取 $L$ 使最小距离超过 $2R_0+\log(b/a)+1$。故各 $\Lambda_j O'$ 彼此严格类空。确实，两点 $\rho v,\rho'v'$ 类空当且仅当 $d_{\mathbb H}(v,v')>|\log(\rho/\rho')|$。

再统一乘 $\eta_n=c_1/n$，$c_1$ 足够小。所有像点有 $t+|y|\le1$，且
$$
        t-|y|=\frac{\eta_n^2\rho^2}{t+|y|}\ge c_2/n^2 .
$$
因此全部像落在 $\mathcal O_{c/n^2}$ 内，$c<c_2$。令 $U_j$ 为相应酉像。伸缩与 Lorentz 群对易，故伸缩读数不变。正锥谱给能量读数至多 $\eta_n^{-1} e^{l_n}\mathcal H(U)=O(n^2)$，伴随同理。

## 期望严格相加

取 $U_n^{\rm tot}=\prod_{j=1}^n U_j$。对 $G=D,H$，有
$$
  (U_n^{\rm tot})^*[G,U_n^{\rm tot}]
                         =\sum_{j=1}^n U_j^*[G,U_j].                  \tag{2}
$$
因为支撑严格类空，每次仅移动其中一片足够小的量仍与其它片类空，故 $[G,U_j]$ 与其它片对易。对乘积求导再用幺正性即可。所需移动量可随 $n$ 缩小，式 (2) 没有有限步位移误差。对伴随亦然。两生成元湮灭真空，左乘右乘真空给 (1)。这里利用局部酉把多片的读数完全相加，不需聚簇速率或独立副本。
