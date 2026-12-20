# 径向传输的对称部分与反向混合的限制

取[径向方程](../radial.md)的有限连通图，$N\ge5$。给两个非负源 $q,p$，置
$$
     d\mu=\frac{FD\,dt}{\int FD\,dt},\qquad
     u_i=U_i/F,\quad v_i=V_i/F,\quad
     c_i=\tfrac12\partial_i\log(F/D),\qquad a_{ij}=J_{ij}/2 .
$$
记向量函数的内积为 $\langle l,r\rangle_\mu=\mathbb E_\mu\sum_i l_i r_i$，引入前向和反向微分表达式
$$
 \begin{split}
  (\mathcal T r)_i&=\partial_i r_i+r_i\partial_i\log F-\sum_j a_{ij}r_j,\\
  (\mathcal T^\dagger l)_i&=-\partial_i l_i-l_i\partial_i\log D
                                                   -\sum_j a_{ij}l_j .
 \end{split}
$$
在边界项为零时二者分部互换。它们的平均是乘法算子 $L=\operatorname{diag}(c)-a$，且 $\mathcal T u=p,\ \mathcal T v=q$。

## 前向的两个解

给两组任意实点权 $f,g$。对 $w=fu+gv$ 可用
$$
      Q(w)=\langle w,Lw\rangle_\mu
                         =\langle w,\mathcal T w\rangle_\mu .         \tag{1}
$$
这里用到 $u_i,v_i$ 在 $t_i=0$ 处消失，而 $D$ 在 $t_i=1$ 处消失。$c_i$ 的奇性至多是 $O((1-t_i)^{-1})$，可积正是由于 $N-2>2$。在每个有限图上其它坐标取端点亦不影响这一界。

以 $\Delta f=f_i-f_j,\ \Delta g=g_i-g_j$，有
$$
 \begin{split}
 Q(fu)&=\sum_i f_i^2 p_i\,\mathbb E_\mu u_i
             +\sum_{i<j}a_{ij}(\Delta f)^2\mathbb E_\mu u_i u_j,\\
 Q(gv)&=\sum_i g_i^2 q_i\,\mathbb E_\mu v_i
             +\sum_{i<j}a_{ij}(\Delta g)^2\mathbb E_\mu v_i v_j,\\
 2\langle fu,Lgv\rangle_\mu
 &=\sum_i f_i g_i\,\mathbb E_\mu (u_i q_i+v_i p_i)\\
 &\quad+\sum_{i<j}a_{ij}\mathbb E_\mu\left[
      (u_i v_j+v_i u_j)\Delta f\Delta g
              +(u_i v_j-v_i u_j)(f_jg_i-f_i g_j)\right].
 \end{split}                                                        \tag{2}
$$
这是将 $\mathcal T(fu)_i=f_i p_i+\sum_j a_{ij}(f_i-f_j)u_j$ 代入 (1) 后极化。即使 $\Delta f\Delta g=0$ 于每条边，最后的反对称项仍需保留。两个单独二次型非负。$p$ 与 $q$ 成正比时 $u$ 与 $v$ 成正比，故 $Q$ 在上述两解空间上也非负。一般的两解非负性在此未证。

另有直接检验，只要 $\sum_j a_{ij}\le(N-4)/4$ 处处成立，$L$ 本身逐点半正定。确实，$F$ 在半径平方上有非负系数。剥离 $D$ 的先验幂后，其余配分也在 $1-t$ 上有非负系数，故
$$
                   c_i\ge\frac{N-4}{4(1-t_i)} .
$$
对角占优即得。这只适用于有限的低耦合范围。

## 反向解与有向配对

给非负数组 $b$，令 $l_i=H_i(b)/D$ 为剩余方向中 $Y_i$ 与 $b\cdot Y$ 的条件二点，则 $\mathcal T^\dagger l=b/2$。可取
$$
 \begin{split}
 Q_+(fu)&=\langle fu,\mathcal T(fu)\rangle_\mu,\\
 Q_-(gl)&=\langle gl,\mathcal T^\dagger(gl)\rangle_\mu
     =\tfrac12\sum_i g_i^2 b_i\,\mathbb E_\mu l_i
       +\sum_{i<j}a_{ij}(\Delta g)^2\mathbb E_\mu l_i l_j,\\
 B(f,g)&=\langle gl,\mathcal T(fu)\rangle_\mu
      =\sum_i f_i g_i p_i\,\mathbb E_\mu l_i+
         \sum_{ij}a_{ij} g_i(f_i-f_j)\,\mathbb E_\mu l_i u_j .
 \end{split}                                                       \tag{3}
$$
注意 $l_i$ 在 $t_i=0$ 处未必消失，$Q_-(gl)$ 包含相应边界项，不直接等于 $Q(gl)$。在 $B$ 中边界项为零。若 $f$ 在 $p$ 上为零、在 $b$ 上为一，且 $g$ 在 $f$ 变化边的两个端点上都为一，则
$$
                B(f,g)=B(f,1)=\tfrac12\sum_i b_i\,\mathbb E_\mu u_i.
$$
所以带图无关常数的 $B(f,g)^2\le C Q_+(fu)Q_-(gl)$ 会给分段截断估计。下节说明对任意 $f,g$ 不能直接取常数一。

## 两点反例

图仅有 $1,2$ 两点，边强 $\beta$。取 $p=\epsilon\mathbf1_{\{1\}},\ q=0$，并令 $b=\mathbf1_{\{2\}}$。先把 $u$ 除以 $\epsilon$，即在 (3) 中也相应地将右端 $p$ 换成 $\mathbf1_{\{1\}}$。由角总荷守恒，$\mu$ 已经是真实无场的半径律，且
$$
       u_1=t_1,\quad u_2=\langle z_2\bar z_1\mid t\rangle_0,\qquad
       l_2=\frac{1-t_2}{N-2},\quad l_1=\langle Y_1Y_2\mid t\rangle_0.
$$
写 $k=\langle s_1\cdot s_2\rangle_0$，有
$\mathbb E_\mu u_1=2/N,\ \mathbb E_\mu u_2=2k/N,\ \mathbb E_\mu l_1=k/N,\ \mathbb E_\mu l_2=1/N$。
取 $f=(1,1+x),\ g=(1+y,1)$。由 (3) 和分部关系
$$
    \tfrac\beta2\,\mathbb E_\mu(u_1 l_2-u_2 l_1)=k/N
$$
得到
$$
 \begin{aligned}
 Q_+(fu)+4Q_-(gl)-4B(f,g)
     &=\frac4N(1-k)-\frac{4k}N(x+y)\\
     &\quad+\frac\beta2\mathbb E_\mu
            \left[x^2 u_1u_2+4 y^2 l_1l_2+4xy u_2 l_1\right].
 \end{aligned}                                                      \tag{4}
$$
让 $\beta\to\infty$。由单边密度 $e^{\beta t}(1-t^2)^{(N-3)/2}$ 在 $-1<t<1$ 上归一，
$\beta(1-k)\to(N-1)/2$，代 $s=\beta(1-t)$ 并用支配收敛即可。两个自旋的平方距离均值趋零，故由条件 Jensen，$u_2-u_1,l_1-l_2$ 都在二次平均中趋零。$t_i$ 各自为 $\mathrm{Beta}(1,(N-2)/2)$，因而
$$
 N(N+2)\,\mathbb E_\mu (u_1u_2,l_1l_2,u_2 l_1)
      \longrightarrow \left(8,\frac{N}{N-2},2\right).
$$
在 (4) 取 $x=2/\beta,\ y=(N-2)/\beta$。代入得
$$
       \boxed{\quad
       \lim_{\beta\to\infty}\beta N
           \big\{Q_+(fu)+4Q_-(gl)-4B(f,g)\big\}=-2 .
       \quad}
$$
因此常数一的有向配对界不成立。取足够大的固定 $\beta$ 后，还可再由连续性加上极小的正 $q$。该反例没有在两段分离的截断下测试，也没有给出 (1) 中两个前向解的反例。
