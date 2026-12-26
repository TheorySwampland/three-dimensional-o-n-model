# 从一枚真实场腿消去二荷上界的对数

**研究推导，待复核。** 沿用[弱磁化平面](layer.md)的三维临界 XY、非零全格距极限、只依赖高度的非负纵场及切向层。$g_r=a_r^2,b_r$ 在零场取值，$G,H,m,U$ 在正场取值。以 $\star$ 表示同向场的共同自由点。假设 $m\le\epsilon_0 a_s$，$\epsilon_0$ 取所引文的小常数。则
$$
     \boxed{\begin{aligned}
       H_{\star y}(x)&\le C m b_r
                  &&(|x-y|_\infty\ge r,\quad 1\le r\le s),\\
                   U&\le C m^2 b_r/g_r
                  &&(1\le r\le s).
     \end{aligned}}                                                  \tag{1}
$$
对层内任意起点 $y$，**第二端为全场**的真实单色路 $\mu_{yh}$，边长 $r\le s$ 的任意层内方块 $F$，$D_F=\sum_{x\in F}(1-p_x^2)$，$\gamma_r=r^2 b_r$，还有
$$
     \boxed{\qquad
        \limsup_{\Lambda\uparrow\mathbb Z^3}
                    \int D_F^k\,d\mu^\Lambda_{yh}
                         \le C_k m \gamma_r^k\qquad(k\ge1).
     \qquad}                                                        \tag{2}
$$
这里 $x,y$ 在同一水平层。$y$ 到 $F$ 的距离任意。只需所选层的磁化满足小量条件。下文先在有限场处理，整层硬场的矩结论可取极限。

## 一枚特别端的费用

$m=0$ 时结论直接由 Ginibre 或总质量得到。否则令
$$
           Z=1+\sup_{1\le r\le s,\ |x-y|_\infty\ge r}
                         \frac{H_{\star y}(x)}{m b_r} .
$$
对固定层及 $s$ 此数有限。取互距至少 $\delta r$ 的 $k$ 个点 $x_i$ 在层内边长 $r$ 的方块中，$y$ 到它们的距离亦至少 $\delta r$，$\delta>0$ 固定。对带 $k$ 组双荷、$y$ 和 $\star$ 各一枚普通腿的任意中性表，有
$$
            C(P)\le C_{k,\delta} Z m b_r^k .                        \tag{3}
$$
确实重复[分离二荷的短偶极递推](layer.md#分离二荷的固定阶上界)。现已得该文 $B\le C$。对普通腿取权 $a_r$，双荷取权 $b_r$，对 $\star$ 唯一一腿改取权 $Z m/a_r$。普通配对中涉及 $\star$ 者付 $m$。只剩一双荷时，若伙伴之一为 $\star$，则用 $Z$ 的定义付 $C Z m b_r$，包括普通伙伴在辅助位置的情形。另一类用所引文 (4)，普通端 $y$ 任意远仍可用。一般递推中只有双荷中心出现于短偶极背景，$\star$ 和 $y$ 各只落入一份输出，故 $Z$ 始终只付一次。两双荷带辅助腿的基本估计仍只涉及局部中心，见[单远端递推](../../large-charge/onefar.md#固定倍率和多标记比较)。这证明 (3)。

## 场路的固定阶矩

在有限自由图中切开 $y$ 到全场的一条单色路，在互异标记 $x_i$ 上各选一次接合。像[同一场路的多个标记](layer.md#一条场路穿过多个标记)一样，沿路交替放置双荷，令 $y$ 端普通复腿与第一枚标记反号，末端复原为原纵场腿。两枚复腿之间的每段内积为二，与场段的内积为一，未要求保留配偶的项也各自非负。故 $\int\prod_i(1-p_{x_i}^2)d\mu_{yh}$ 至多为对应复磁矩求和乘 $C_k$。复表总荷为 $\pm1$，恰用一枚 $\star$ 补齐。固定位置后送自由极限即得 (3) 的上界。

选择 $D_2<\rho<2$ 及充分大的固定整数 $k$ 使 $k(2-\rho)>2$。同文[层内分格](layer.md#层内分格与吸收)时，除抽取的 $k$ 枚标记要两两分离，另要求到 $y$ 分离。若合格概率不到一半，仍有单格承载固定比例，因为 $y$ 的一格邻域最多覆盖固定个数的子格。故取充分大固定整数 $L$，$\delta=1/L$，对 $r=L^j$，
$$
    M_k(r)\le C_k L^2 M_k(r/L)+C_{k,L} Zm\gamma_r^k ,
$$
其中 $M_k(r)$ 是 (2) 左端对层内全部方块位置及 $y$ 的上确界。底层用 $D_F\le1$ 和总质量 $m$，即得 $M_k(r)\le C_k Zm\gamma_r^k$。一般 $r$ 用有界多个较小的幂次方块覆盖。以总质量 $m$ 作 Hölder，
$$
              M_1(r)\le C_k Z^{1/k} m \gamma_r .                   \tag{4}
$$

## 返回一个标记

给 $|x-y|_\infty\ge r$，选层内边长可比于 $r$ 的方块 $A$，到 $x$ 的距离也可比于 $r$。任一 $w\in A$，由[同号三角](../../large-charge/collisionlimit.md#两条格点比较)，
$$
     H_{\star y}(x)\, G(x,w)
         \le H_{\star w}(x)\,G(x,y)+m H_{w y}(x).
$$
$G(x,w)\ge c g_r$，$G(x,y)\le Cg_r$，$H_{w y}(x)\le C b_r g_r$ 由[弱场层 (4)](layer.md#分离二荷的固定阶上界)。所以
$$
        H_{\star y}(x)\le C m b_r+
                               C\operatorname{av}_{w\in A}H_{\star w}(x).
$$
在 $H_{\star w}(x)=\langle z_x^2\bar z_w\rangle_h$ 的实配对中，一枚 $x$ 腿直接配到 $w$ 的贡献为 $4 B_x(w,h)$，其中 $2B_x(w,h)=\int(1-p_x^2)d\mu_{wh}$，见[指定配对](../../large-charge/defect.md#两个指定配对终点)。若两枚均配到场，先抽出它们，再按 Ginibre 恢复剩余的一枚 $w$ 腿，至多付 $U m$。由[弱场层 (2)](layer.md#层内的初步比较)，$U\le C b_r$。对前一项利用切向平移，把 $w$ 移至原点，$x$ 移至 $x-w$。这些极限中的 $B_x(w,h)$ 也可用 $\langle Y_x X_x Y_w\rangle_h$ 表示，故确有平移不变性。由 (4)，
$$
       \operatorname{av}_{w\in A}H_{\star w}(x)
                 \le C U m + C r^{-2} M_1(r)
                 \le C_k (1+Z^{1/k})m b_r .
$$
于是 $Z\le C_k(1+Z^{1/k})$，证明第一行及 (2)。最后用 $U G(x,y)\le2m H_{\star y}(x)$，取 $|x-y|_\infty=r$ 即为 (1) 第二行。
